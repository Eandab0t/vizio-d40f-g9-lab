# Level 2 baseline: what stock SmartCast should already do

The Level 2 target is a headless appliance *without* replacing the operating system. This document states that target as testable checks with expected answers, drawn from interfaces already mapped, so that the baseline can be confirmed rather than assumed the moment the sign-off sheet is approved.

**Nothing here has been run.** Every check is `Proposed`; the ones covered by the approval request cite their sign-off ID. This is a baseline specification, not a result.

## Already established (not re-tested here)

| Capability | Evidence |
|---|---|
| Headless Ethernet operation, no panel required | E-004 |
| Device info readable over the LAN at a documented path | E-005 |
| Cast metadata and build strings readable | E-006 |
| A newer vendor update package exists and was examined offline only | E-011, E-013 |

## Checks

| ID | Check | Exact action | Expected response | Confirms | If it differs |
|---|---|---|---|---|---|
| L2-01 | Device information is readable without authentication | `GET http://<tv>:7345/state/device/deviceinfo` | JSON containing the system version and platform build already recorded (E-005) | Level 2 has a read-only information surface | Record the status code and any auth challenge; do not retry with credentials |
| L2-02 | Cast receiver identity is queryable | `GET http://<tv>:8008/setup/eureka_info` | JSON with `name`, `device_info`, `build_version` | The set is a Cast receiver independently of SmartCast | A 403/404 localises the change to the Cast stack, not the network |
| L2-03 | Cast app inventory is visible | Same endpoint, `detail=all` if the firmware supports it | An `applications` or `app_names` array | Which receivers exist (Cast, and any others) | Absence narrows Level 2 to metadata only |
| L2-04 | Volume and mute state are readable | `GET http://<tv>:8008/audio/volume` (documented Cast path) | JSON with `level` and `muted` | A control surface exists that does not need the remote | Note the exact path if the firmware names it differently |
| L2-05 | Port 9000 serves something documented-but-unlisted | One `GET /` to port 9000 ([N-016](live-check-signoff.md)) | Any HTTP response, including 4xx, plus its `Server` header | Whether a second service exists at all | Connection refused is a result: the port is closed |
| L2-06 | Port 8443 is a TLS management surface | One TLS handshake to port 8443, no certificate acceptance, no data ([N-016](live-check-signoff.md)) | A peer certificate or a clean refusal | Whether encrypted management exists | Refusal or reset is a result |
| L2-07 | The set reports its own uptime | Ten spaced reads of L2-02, comparing any timestamp or uptime field ([N-017](live-check-signoff.md)) | Monotonic field, or a stable identity across samples | The uptime monitors this project wants can be built on stock interfaces | No uptime field means the monitor must derive reachability instead |
| L2-08 | The USB port is seen by the stock stack | One metadata read of the allowed USB path ([U-003](test-catalog.md)) | A device or mount entry for the attached drive | Whether USB media is available to a headless appliance | Absence means the drive is not mounted, which is itself the answer |
| L2-09 | SmartCast survives without a display | Repeat L2-01 with the panel unplugged or the set in its normal headless state | Same response as L2-01 | The appliance does not need the panel | Any change means headless operation is partial |
| L2-10 | No unsolicited outbound behaviour is introduced by these reads | Observe only whether the read itself triggers new connections back to the requester | No callback, no new port opened toward the requester | The baseline is passive | Record it; do not chase the traffic |

## What Level 2 would then consist of

If L2-01, L2-02, L2-07 and L2-09 hold, the stock set is already: an Ethernet-attached device that reports its own identity and state over documented HTTP paths, with no display and no modification — which is the Level 2 deliverable as stated. L2-05/L2-06 decide whether there is more surface than that. Absent L2-07's uptime field, an uptime monitor becomes an external reachability check rather than a device-side one.

## Boundaries

- Every request is a read. No `PUT`, no `POST`, no `setup/configure`, no app launch, no `reboot`.
- No credentials are sent, guessed or replayed; a 401 is recorded as a 401.
- One request per endpoint, except L2-07's ten spaced samples, which are the point of that check.
- Results stay local until reviewed for identifiers; the repository records findings, never addresses or device names.
