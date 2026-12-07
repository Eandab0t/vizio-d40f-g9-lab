# Tools

`check_docs.py` performs offline Markdown link and privacy-pattern checks. It does not contact the TV or the internet.

Any future SmartCast monitor must be read-only by default, use a locally configured host, redact identifiers, avoid subnet scans, and never write device settings.

## Offline firmware manifest

`python tools/firmware_manifest.py PATH_TO_LOCAL_ZIP` computes a SHA-256 digest and lists ZIP member names and sizes without extracting or executing anything. Run against a locally retained, lawfully obtained archive. Output is local research data; review names and metadata before publishing any excerpt. No firmware file is provided or downloaded by this tool.
