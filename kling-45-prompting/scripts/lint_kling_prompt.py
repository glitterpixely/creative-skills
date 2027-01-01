#!/usr/bin/env python3
"""Pre-flight linter for Kling 4.5 Preview, Kling 4.0, and Kling 4.0 Flash video prompts.

Checks mechanical prompt hygiene, cross-model syntax bleed, payload purity,
screen-space direction projection, model duration/token caps, and optional
first/tail image header dimensions (PNG/JPEG/WebP) with zero third-party deps.
"""

from __future__ import annotations

import argparse
import json
import re
import struct
import sys
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Optional

MODEL_SPECS = {
    "4.5-preview": {"min_dur": 3, "max_dur": 45, "max_tokens": 16000},
    "4.0": {"min_dur": 3, "max_dur": 30, "max_tokens": 8000},
    "4.0-flash": {"min_dur": 3, "max_dur": 20, "max_tokens": None},
}

ASPECT_RATIOS = {
    "21:9": 21.0 / 9.0,
    "16:9": 16.0 / 9.0,
    "4:3": 4.0 / 3.0,
    "1:1": 1.0,
    "3:4": 3.0 / 4.0,
    "9:16": 9.0 / 16.0,
}

# Cross-model / unsupported token syntax
CROSS_MODEL_PATTERNS = [
    (
        re.compile(r"@(?:Image|Video|Audio)\s*\d+", re.IGNORECASE),
        "CROSS_MODEL_SYNTAX",
        "Seedance-style @Image/@Video/@Audio handle found; use plain prose or live Kling surface handles.",
    ),
    (
        re.compile(r"@material:\d+", re.IGNORECASE),
        "CROSS_MODEL_SYNTAX",
        "Unsupported @material:ID reference syntax found.",
    ),
    (
        re.compile(r"@(?:图|图片|视频|音频)\s*\d+"),
        "CROSS_MODEL_SYNTAX",
        "Unsupported @图/@视频/@音频 slot syntax found.",
    ),
    (
        re.compile(r"<\s*(?:Subject|Character|Scene|Element)\s*\d+\s*>", re.IGNORECASE),
        "CROSS_MODEL_SYNTAX",
        "H3-style <Subject N> tag found; remove or translate to Kling prose.",
    ),
    (
        re.compile(r"\{\{\s*Image\s*\d+\s*\}\}", re.IGNORECASE),
        "CROSS_MODEL_SYNTAX",
        "Template {{Image N}} placeholder found.",
    ),
    (
        re.compile(r"(?:^|\s)--(?:ar|sref|v|raw|stylize|chaos|weird|no)\b", re.IGNORECASE),
        "CROSS_MODEL_SYNTAX",
        "Midjourney CLI flag (--ar/--sref/--v/--raw/etc.) found inside video prompt prose.",
    ),
]

# Payload purity: leaked human/workflow commentary, URLs, or review verdicts
PAYLOAD_PURITY_PATTERNS = [
    (
        re.compile(r"https?://\S+", re.IGNORECASE),
        "PAYLOAD_URL",
        "External URL leaked into prompt text.",
    ),
    (
        re.compile(r"^\s*(?:PASS|FAIL|REPAIR|VERDICT|BLOCKING_FINDINGS)\s*[:：]", re.MULTILINE),
        "PAYLOAD_REVIEW_TAG",
        "Review/verdict label leaked into prompt text.",
    ),
    (
        re.compile(
            r"\b(?:per user request|as requested by the user|add BGM in post|"
            r"add music in post|add sound in post|fix in post|as shown in the reference|"
            r"see reference image)\b",
            re.IGNORECASE,
        ),
        "PAYLOAD_META_COMMENTARY",
        "Human/post-production meta-commentary found; describe only visible pixels and audible sound.",
    ),
    (
        re.compile(
            r"根据用户(?:要求|提供|意图)|按用户要求|后期(?:再配|自配|添加|合成)|"
            r"如首帧所示|见参考图"
        ),
        "PAYLOAD_META_COMMENTARY",
        "Human/post-production meta-commentary found; describe only visible pixels and audible sound.",
    ),
    (
        re.compile(r"\b(?:TODO|TBD|FIXME)\b"),
        "PAYLOAD_PLACEHOLDER",
        "Unfilled placeholder marker (TODO/TBD/FIXME) found.",
    ),
]

# Kling 4.5 Preview prompt hygiene
HEX_COLOR_RE = re.compile(r"(?:HEX\s*)?#[0-9A-Fa-f]{6}\b")
HARD_CUT_BLACK_RE = re.compile(r"\bhard\s+cut\s+to\s+black\b", re.IGNORECASE)
STYLE_MAGNET_RE = re.compile(
    r"\b(?:anime|sakuga|cel[- ]shaded|TV[- ]anime|wuxia|xianxia|donghua)\b",
    re.IGNORECASE,
)
FLATTENING_VERB_RE = re.compile(
    r"\b(?:calmly|composed|never\s+shout|subtle\s+movement|gently\s+moves?)\b",
    re.IGNORECASE,
)
WHISPER_SPELL_RE = re.compile(r"\bwhispers?\s+(?:a\s+)?(?:spell|incantation|words?)\b", re.IGNORECASE)

# Screen-space projection gate: flag unprojected world compass directions
WORLD_COMPASS_EN_RE = re.compile(
    r"\b(?:(?:from|to|toward|towards|heads?|heading|faces?|facing|moves?|moving|"
    r"runs?|running|walks?|walking|sprints?|sprinting|turns?|turning|drifts?|drifting|"
    r"flies?|flying|looks?|looking)\s+"
    r"(?:the\s+)?(?:north|south|east|west|northeast|northwest|southeast|southwest)|"
    r"(?:north|south|east|west|northeast|northwest|southeast|southwest)wards?|"
    r"world[-_ ](?:left|right|north|south|east|west))\b",
    re.IGNORECASE,
)
WORLD_COMPASS_ZH_RE = re.compile(
    r"[朝往向](?:东南|东北|西南|西北|[东南西北])(?![方面边装服餐瓜式京亚洋海风])|"
    r"(?<![东西南北])(?:东南|东北|西南|西北|[东南西北])(?:边|侧|端|角)(?!西)"
)
SCREEN_SPACE_ANCHOR_RE = re.compile(
    r"\b(?:screen[- ]?(?:left|right|center|top|bottom)|foreground|midground|background|"
    r"upper[- ]?(?:left|right)|lower[- ]?(?:left|right)|toward\s+(?:the\s+)?(?:camera|lens)|"
    r"away\s+from\s+(?:the\s+)?(?:camera|lens))\b|"
    r"画面?[左右上下中]|画[左右]|前景|中景|后景|(?:朝|正对|背对|面向|远离)镜头",
    re.IGNORECASE,
)


@dataclass
class Issue:
    severity: str  # "error" or "warning"
    code: str
    message: str


def estimate_tokens(text: str) -> int:
    cjk_chars = len(re.findall(r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]", text))
    non_cjk = re.sub(r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]", " ", text)
    words = len(non_cjk.split())
    return int(cjk_chars * 1.15 + words * 1.35)


def read_image_size(path: Path) -> Optional[tuple[int, int]]:
    """Read (width, height) from PNG, JPEG, or WebP headers without external libs."""
    data = path.read_bytes()
    # PNG
    if len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", data[16:24])
        return w, h
    # WebP (RIFF....WEBP)
    if len(data) >= 30 and data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        chunk = data[12:16]
        if chunk == b"VP8X" and len(data) >= 30:
            w = 1 + int.from_bytes(data[24:27], "little")
            h = 1 + int.from_bytes(data[27:30], "little")
            return w, h
        if chunk == b"VP8 " and len(data) >= 30:
            w, h = struct.unpack("<HH", data[26:30])
            return w & 0x3FFF, h & 0x3FFF
        if chunk == b"VP8L" and len(data) >= 25:
            bits = struct.unpack("<I", data[21:25])[0]
            return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    # JPEG
    if len(data) >= 4 and data[:2] == b"\xff\xd8":
        i = 2
        sof_markers = {
            0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
            0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF,
        }
        while i + 4 <= len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            while i < len(data) and data[i] == 0xFF:
                i += 1
            if i >= len(data):
                break
            marker = data[i]
            i += 1
            if marker in (0xD8, 0xD9, 0x01) or 0xD0 <= marker <= 0xD7:
                continue
            if i + 2 > len(data):
                break
            seg_len = struct.unpack(">H", data[i : i + 2])[0]
            if marker in sof_markers and i + 7 <= len(data):
                h, w = struct.unpack(">HH", data[i + 3 : i + 7])
                return w, h
            i += seg_len
    return None


def _check_image(
    img_path: Path,
    role: str,
    target_ratio: Optional[float],
    issues: list[Issue],
) -> Optional[tuple[int, int]]:
    if not img_path.exists():
        issues.append(Issue("error", "IMAGE_MISSING", f"{role} image not found: {img_path}"))
        return None
    size = read_image_size(img_path)
    if size is None:
        issues.append(
            Issue("warning", "IMAGE_HEADER_UNREADABLE", f"Could not parse dimensions of {role}: {img_path}")
        )
        return None
    w, h = size
    short_edge = min(w, h)
    long_edge = max(w, h)
    if short_edge < 300:
        issues.append(
            Issue("error", "IMAGE_TOO_SMALL", f"{role} short edge is {short_edge}px (<300px minimum).")
        )
    if long_edge > 4096:
        issues.append(
            Issue("warning", "IMAGE_OVER_4096", f"{role} dimension {w}x{h} exceeds 4096px Reference Sheet ceiling.")
        )
    ratio = w / float(h)
    if ratio < 0.4 or ratio > 2.5:
        issues.append(
            Issue("error", "IMAGE_RATIO_BOUNDS", f"{role} aspect ratio {ratio:.2f} outside Kling 0.4–2.5 range.")
        )
    if target_ratio is not None:
        drift = abs(ratio - target_ratio) / target_ratio
        if drift > 0.08:
            issues.append(
                Issue(
                    "warning",
                    "ASPECT_RATIO_DRIFT",
                    f"{role} ({w}x{h}, ratio {ratio:.2f}) drifts {drift * 100:.1f}% (>8%) from target {target_ratio:.2f}.",
                )
            )
    return size


def lint_prompt(
    text: str,
    *,
    model: str = "4.5-preview",
    duration: Optional[float] = None,
    aspect_ratio: Optional[str] = None,
    stylized_lock: bool = False,
    action_mode: bool = False,
    first_image: Optional[Path] = None,
    tail_image: Optional[Path] = None,
) -> dict:
    issues: list[Issue] = []
    spec = MODEL_SPECS[model]
    est_tokens = estimate_tokens(text)

    if not text.strip():
        issues.append(Issue("error", "EMPTY_PROMPT", "Prompt text is empty."))

    if spec["max_tokens"] is not None and est_tokens > spec["max_tokens"]:
        issues.append(
            Issue(
                "error",
                "TOKEN_CAP_EXCEEDED",
                f"Estimated tokens ({est_tokens}) exceed {model} cap ({spec['max_tokens']}).",
            )
        )

    if duration is not None:
        if duration < spec["min_dur"] or duration > spec["max_dur"]:
            issues.append(
                Issue(
                    "error",
                    "DURATION_OUT_OF_RANGE",
                    f"Duration {duration}s outside {model} range ({spec['min_dur']}–{spec['max_dur']}s).",
                )
            )

    for pattern, code, msg in CROSS_MODEL_PATTERNS:
        if pattern.search(text):
            issues.append(Issue("error", code, msg))

    for pattern, code, msg in PAYLOAD_PURITY_PATTERNS:
        if pattern.search(text):
            issues.append(Issue("error", code, msg))

    if model == "4.5-preview":
        if HEX_COLOR_RE.search(text):
            issues.append(
                Issue(
                    "error",
                    "HEX_CODE_IN_VIDEO_PROMPT",
                    "#HEX color strings degrade fidelity or leak as text on Kling 4.5 Preview; describe colors visually.",
                )
            )
        if HARD_CUT_BLACK_RE.search(text):
            issues.append(
                Issue(
                    "warning",
                    "HARD_CUT_TO_BLACK",
                    "'hard cut to black' often cues invented end credits on 4.5 Preview; omit unless wanting a title card.",
                )
            )
        if WHISPER_SPELL_RE.search(text) and not re.search(
            r"\b(?:no\s+dialogue|wordless|silent|no\s+speech)\b", text, re.IGNORECASE
        ):
            issues.append(
                Issue(
                    "warning",
                    "UNANCHORED_WHISPER",
                    "Vague whispered speech can trigger unrequested Mandarin voice on 4.5 Preview; quote exact words or state 'no dialogue'.",
                )
            )

    # Detect mixed Chinese + English prompt drift (>12 CJK chars AND >25 English words)
    cjk_count = len(re.findall(r"[\u4e00-\u9fff]", text))
    latin_words = len(re.findall(r"\b[A-Za-z]{3,}\b", text))
    if cjk_count >= 12 and latin_words >= 25:
        issues.append(
            Issue(
                "warning",
                "MIXED_LANGUAGE_PROMPT",
                f"Mixed Chinese ({cjk_count} chars) and English ({latin_words} words) detected; single-language prose is cleaner on Kling 4.5.",
            )
        )

    if stylized_lock:
        found = sorted({m.group(0) for m in STYLE_MAGNET_RE.finditer(text)})
        if found:
            issues.append(
                Issue(
                    "error",
                    "STYLE_MAGNET_TERM",
                    f"Stylized-lock mode forbids style-magnet terms ({', '.join(found)}); describe physical line, fill, lens, and grain instead.",
                )
            )

    if action_mode:
        found = sorted({m.group(0) for m in FLATTENING_VERB_RE.finditer(text)})
        if found:
            issues.append(
                Issue(
                    "warning",
                    "FLATTENING_MOTION_TERM",
                    f"Action-mode stall/flattening wording ({', '.join(found)}) can trigger slow motion or frozen holds.",
                )
            )

    # Screen-space projection gate
    compass_hits = [m.group(0) for m in WORLD_COMPASS_EN_RE.finditer(text)] + [
        m.group(0) for m in WORLD_COMPASS_ZH_RE.finditer(text)
    ]
    if compass_hits:
        has_screen_anchor = bool(SCREEN_SPACE_ANCHOR_RE.search(text))
        issues.append(
            Issue(
                "warning" if has_screen_anchor else "error",
                "UNPROJECTED_COMPASS_DIRECTION",
                f"World compass direction ({', '.join(compass_hits[:4])}) found; project motion/light into camera-relative screen space (screen-left/right, foreground/background, toward lens).",
            )
        )

    # Image header checks
    target_ratio = ASPECT_RATIOS.get(aspect_ratio) if aspect_ratio else None
    sizes = {}
    if first_image is not None:
        sizes["first_image"] = _check_image(first_image, "first_image", target_ratio, issues)
    if tail_image is not None:
        sizes["tail_image"] = _check_image(tail_image, "tail_image", target_ratio, issues)
        if sizes.get("first_image") and sizes.get("tail_image"):
            r1 = sizes["first_image"][0] / float(sizes["first_image"][1])
            r2 = sizes["tail_image"][0] / float(sizes["tail_image"][1])
            if abs(r1 - r2) / max(r1, r2) > 0.08:
                issues.append(
                    Issue(
                        "warning",
                        "FIRST_TAIL_RATIO_MISMATCH",
                        f"first_image ratio ({r1:.2f}) and tail_image ratio ({r2:.2f}) differ by >8%.",
                    )
                )

    errors = [i for i in issues if i.severity == "error"]
    warnings = [i for i in issues if i.severity == "warning"]
    return {
        "ok": len(errors) == 0,
        "model": model,
        "estimated_tokens": est_tokens,
        "error_count": len(errors),
        "warning_count": len(warnings),
        "issues": [asdict(i) for i in issues],
    }


def _make_png(path: Path, width: int, height: int) -> None:
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    data = b"\x89PNG\r\n\x1a\n" + struct.pack(">I", len(ihdr)) + b"IHDR" + ihdr + b"\x00\x00\x00\x00"
    path.write_bytes(data)


def run_self_test() -> int:
    # 1. Clean 4.5 Preview action prompt passes
    clean = (
        "Thick sketchy charcoal ink outlines, flat matte gouache fills, warm paper grain, zero 3D shading. "
        "0.0-3.0s: The courier vaults over the wet stone railing from screen-left toward screen-right as the camera tracks laterally on the near side. "
        "3.0-8.0s: Boots plant into rain-slick slate, compressing low before snapping into a high arc; sharp leather scuff and stone crack foley, no music, no dialogue, no burned-in subtitles, clean frame."
    )
    res = lint_prompt(clean, model="4.5-preview", duration=15, stylized_lock=True, action_mode=True)
    assert res["ok"] and res["warning_count"] == 0, f"Expected clean pass, got: {res}"

    # 2. Catches #HEX, cross-model @Image 1, style magnet, compass direction, and meta-commentary
    dirty = (
        "Use @Image 1 in anime style with #FF2233 glow. Per user request, add BGM in post. "
        "The knight runs north toward the castle. Hard cut to black."
    )
    res2 = lint_prompt(dirty, model="4.5-preview", duration=60, stylized_lock=True)
    codes = {i["code"] for i in res2["issues"]}
    expected = {
        "DURATION_OUT_OF_RANGE",
        "CROSS_MODEL_SYNTAX",
        "HEX_CODE_IN_VIDEO_PROMPT",
        "PAYLOAD_META_COMMENTARY",
        "STYLE_MAGNET_TERM",
        "UNPROJECTED_COMPASS_DIRECTION",
        "HARD_CUT_TO_BLACK",
    }
    assert expected.issubset(codes), f"Missing expected codes {expected - codes}; got {codes}"

    # 3. Binary PNG header check catches aspect-ratio drift and tiny image
    with tempfile.TemporaryDirectory() as td:
        p1 = Path(td) / "ok.png"
        p2 = Path(td) / "mismatch.png"
        p3 = Path(td) / "tiny.png"
        _make_png(p1, 1920, 1080)
        _make_png(p2, 1080, 1920)
        _make_png(p3, 200, 200)

        r_ok = lint_prompt(clean, aspect_ratio="16:9", first_image=p1)
        assert r_ok["ok"] and r_ok["warning_count"] == 0, f"Expected image pass, got {r_ok}"

        r_drift = lint_prompt(clean, aspect_ratio="16:9", first_image=p1, tail_image=p2)
        drift_codes = {i["code"] for i in r_drift["issues"]}
        assert "ASPECT_RATIO_DRIFT" in drift_codes and "FIRST_TAIL_RATIO_MISMATCH" in drift_codes, r_drift

        r_tiny = lint_prompt(clean, first_image=p3)
        assert not r_tiny["ok"] and any(i["code"] == "IMAGE_TOO_SMALL" for i in r_tiny["issues"]), r_tiny

    print("lint_kling_prompt.py --self-test: ALL PASSED")
    return 0


def main(argv: Optional[Iterable[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Pre-flight linter for Kling 4.5 / 4.0 prompts.")
    parser.add_argument("prompt_file", nargs="?", help="Path to prompt text file (or '-' for stdin).")
    parser.add_argument("--model", choices=sorted(MODEL_SPECS.keys()), default="4.5-preview")
    parser.add_argument("--duration", type=float, default=None)
    parser.add_argument("--aspect-ratio", choices=sorted(ASPECT_RATIOS.keys()), default=None)
    parser.add_argument("--stylized-lock", action="store_true", help="Flag anime/sakuga/cel-shaded style magnets.")
    parser.add_argument("--action-mode", action="store_true", help="Flag stall/flattening verbs.")
    parser.add_argument("--first-image", type=Path, default=None)
    parser.add_argument("--tail-image", type=Path, default=None)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.self_test:
        return run_self_test()

    if not args.prompt_file:
        parser.error("Provide a prompt_file, '-' for stdin, or --self-test.")

    text = sys.stdin.read() if args.prompt_file == "-" else Path(args.prompt_file).read_text(encoding="utf-8")
    result = lint_prompt(
        text,
        model=args.model,
        duration=args.duration,
        aspect_ratio=args.aspect_ratio,
        stylized_lock=args.stylized_lock,
        action_mode=args.action_mode,
        first_image=args.first_image,
        tail_image=args.tail_image,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
