# Security Policy

## Scope

This policy covers the skills, standalone Python 3 validation scripts, documentation, and GitHub Actions workflows in **`glitterpixely/creative-skills`**.

- All bundled Python validators and linters use only the Python standard library and make no outbound network requests.
- Model generation runs on third-party creative platforms using your own account and credentials; this repository never stores or requests API keys.

## Reporting a Vulnerability or Privacy Issue

If you find a security issue, unsafe workflow/script behavior, or unintended credential/private-data exposure in this repository, please **do not** open a public issue.

Instead, report it privately via GitHub Security Advisories:

- **Private report:** <https://github.com/glitterpixely/creative-skills/security/advisories/new>

Please include:
- The affected file path (and commit SHA, if relevant)
- A clear description of the issue and potential impact
- Steps to reproduce or a minimal proof of concept

## Safe Usage Guidelines

- Never paste API keys, auth tokens, or private/unreleased media into public issues, pull requests, or prompt examples.
- Review any third-party prompts or scripts before running them in an automated agent environment.
