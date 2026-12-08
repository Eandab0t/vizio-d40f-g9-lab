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

## Control-plane map (offline, from project tooling and the reviewed client)

| Surface | Transport | Operations | Authentication | Read-only | What it reveals about the device |
| --- | --- | --- | --- | --- | --- |
| Deviceinfo | HTTPS `:7345` `/state/device/deviceinfo` | model, platform/build, SCPL, Cast build, release year | none observed for GET (self-signed certificate) | Yes | The platform build string (how `MTK5581-1.3.x` was learned) and the SCPL service identity |
| Eureka | HTTP `:8008` `/setup/eureka_info` | build, cast revision, uptime, setup state, enrollment flag | none observed | Yes | Cast stack version and provisioning/boot state |
| Port 9000 | unestablished | none established | unknown | untested | unknown |
| Port 8443 | unestablished | none established | unknown | untested | unknown |
| Control API (documented by the community client, not verified here) | HTTPS `:7345` | power, input select, volume, app launch, remote key, text entry, pairing | pairing with the on-screen PIN for writes | Mixed; writes need pairing | Input/app state model and the service family behind the API |

Only the two endpoint paths above are recorded as verified shapes; other operations are listed by family because their exact paths were not confirmed on this unit. No live request is part of this map.

### Read-only checks that would answer each open question

| Question | Check | Acceptance |
| --- | --- | --- |
| Does the firmware expose model or chipset fields not yet recorded? | One GET of the documented deviceinfo endpoint, parsed offline with the monitor allowlist | A new allowlisted field appears, or NOT OBSERVED |
| Do ports 9000 and 8443 speak HTTP or TLS at all? | One bounded GET to each already-known open port on the confirmed target | A status line or TLS banner is captured, or NOT OBSERVED |
| Is uptime monotonic across spaced samples? | Ten spaced samples, no induced reboot (N-008/N-009) | Latency and uptime series recorded |
| Does the metadata surface track input or power state? | Two samples separated by an input change made with the existing remote | Field diff recorded; cause not attributed |

All four are blocked by the live-contact gate; none has been run.

## Limits

- Metadata/state supports monitoring only.
- Cast/DIAL/SmartCast control APIs are not a Linux shell or arbitrary execution interface.
- get-air/vizio (community library) is a pairing/control reference, not root access; fresh pairing normally needs a TV-displayed PIN (a disconnected panel may prevent that).
- No SSH/Telnet/ADB shell observed.

## Proposed read-only monitoring

A PC-side read-only monitor may poll only the already-known deviceinfo/eureka endpoints on the confirmed target and record availability/latency/redacted model-firmware-power state. No scan, no pairing, no settings writes, no app launch.
