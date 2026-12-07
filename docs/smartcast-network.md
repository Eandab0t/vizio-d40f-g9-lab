# SmartCast and network observations

## Recorded targeted port check (confirmed target only, point-in-time)

| Port | Observation | Interpretation |
|---|---|---|
| 7345 | Open | SmartCast HTTPS/API surface (deviceinfo observed here) |
| 9000 | Open | SmartCast-related service |
| 8008 | Open | Cast / Eureka info |
| 8443 | Open | Purpose not established |
| 22 | Closed | No SSH listener observed |
| 23 | Closed | No Telnet listener observed |
| 5555 | Closed | No ADB listener observed |
| 80 / 443 | Closed | No listener observed during check |
| 9080 / 9527 | Closed | No listener observed during check |

Snapshot only; not a permanent inventory. No subnet scan performed.

## Read-only information observed

- Eureka/Cast endpoint (port 8008) returned device name, build/cast version, setup/connected/ethernet state, uptime (redacted values not committed; private identifiers excluded).
- SmartCast deviceinfo (port 7345, HTTPS, read-only GET) returned model, platform/firmware component strings (VIZIOS/SCPL/API/CAST_NAME), capabilities, and system info. Full raw response not committed because it contains private identifiers (serial/MAC/DIID/local IP context).
- Firmware-search support page (Vizio, browser) confirmed most-recent version listing for this unit using serial number entered during local lookup; serial not recorded in repo.

## Limits

- Metadata/state supports monitoring only.
- Cast/DIAL/SmartCast control APIs are not a Linux shell or arbitrary execution interface.
- get-air/vizio (community library) is a pairing/control reference, not root access; fresh pairing normally needs a TV-displayed PIN (a disconnected panel may prevent that).
- No SSH/Telnet/ADB shell observed.

## Proposed read-only monitoring

A PC-side read-only monitor may poll only the already-known deviceinfo/eureka endpoints on the confirmed target and record availability/latency/redacted model-firmware-power state. No scan, no pairing, no settings writes, no app launch.
