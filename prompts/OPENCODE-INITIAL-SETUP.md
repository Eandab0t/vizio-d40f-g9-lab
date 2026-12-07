# OpenCode task — initialize `vizio-d40f-g9-lab`

Local path: `E:\\Ean server assests\\Ean Applications\\Programs\\EanHost-TV`
GitHub owner: `Eandab0t`
Repository: `vizio-d40f-g9-lab`
Expected remote: `https://github.com/Eandab0t/vizio-d40f-g9-lab`
Default branch: `main`

## Objective
Populate and verify this research repository, preserve all existing work, read the cited prior art, document the exact D40f-G9 evidence, run offline documentation tests, and create/push the GitHub repository if `gh` is already authenticated.

## First: inspect safely
1. Confirm the exact Windows path.
2. If it exists, inspect its contents, `git status`, branch, and remotes.
3. Preserve all files, uncommitted changes, branches, and history. Never reset, clean, delete, or overwrite.
4. If it contains unrelated work, stop and report before merging.
5. Check whether the GitHub repo already exists before creating anything.

## Documentation and research
Read `README.md`, `STATUS.md`, `AGENTS.md`, and all relevant `docs/` files.
Read:
- https://github.com/Alexflo98/Vizio-Root
- https://github.com/Alexflo98/Vizio-Root/blob/main/docs/mg186-resume-here.md
- https://github.com/Alexflo98/Vizio-Root/blob/main/docs/mg186-alpine-usb-os-guide.md
- https://blog.exploitee.rs/?p=901
- https://opencve.alliance.unm.edu/cve/CVE-2021-27944
- https://www.l9group.com/advisories/vizio-tv-unauthenticated-remote-code-execution/
- https://github.com/opensource-vizio
- https://github.com/get-air/vizio
- https://support.vizio.com/s/article/Firmware-Information-156?language=en_US

For every source, record model, board/platform, firmware, what was actually tested, and what cannot be transferred to the D40f-G9. Do not assume MG186 and MT5581 compatibility.

## USB
A USB drive is already physically connected to the TV. Do not format, write, partition, create autorun files, place payloads, or install firmware. Do not assume it is mounted or bootable. Document only verified facts.

## Security and device boundaries
- Do not repeat network discovery or scan any device.
- Do not execute exploits, authentication bypasses, command injection, arbitrary code execution, or persistence.
- Do not modify TV settings, firmware, boot partitions, or USB contents.
- Do not connect to the DEBUG header.
- Do not include serial, MAC, DIID, private IP, pairing tokens, credentials, keys, proprietary firmware, raw dumps, or secret-bearing captures in Git.
- If a future research step requires a live exploit or device modification, stop and request a separate explicit decision.

## Tests
Run:
```powershell
python tools/check_docs.py
python -m unittest discover -s tests -v
git diff --check
```
Fix documentation/test failures without adding dependencies.

## GitHub
Check:
```powershell
gh auth status
gh repo view Eandab0t/vizio-d40f-g9-lab
```
If the repo does not exist, `gh` is authenticated, and the working tree passes privacy review, create a **public** repo and push `main`:
```powershell
gh repo create Eandab0t/vizio-d40f-g9-lab --public --source . --remote origin --push
```
If `gh` is missing or unauthenticated, do not install it or request tokens; leave the local repository prepared and report the exact blocker. If the remote already exists, verify ownership and preserve remote history. Never force-push.

Before public push, verify that no serial, MAC, DIID, private IP, credentials, pairing token, private key, firmware binary, flash dump, packet capture, or exploit payload is present. If anything sensitive is found, do not publish.

## Initial commit
If this is not already a repository, initialize `main`. Review staged changes before commit. Use:
```powershell
git add README.md STATUS.md AGENTS.md SECURITY.md .gitignore docs tools tests prompts experiments research .github
git diff --cached --check
git commit -m "docs: initialize D40f-G9 research lab"
```
Preserve existing history and uncommitted user work.

## Final report
Report exact local path, repo/remote URL, whether created/pushed, changed files, sources read, tests and exact results, preserved existing work, new findings, unknowns, and the smallest safe next step. Do not claim hardware testing unless performed on this exact D40f-G9.
