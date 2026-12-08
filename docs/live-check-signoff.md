# Proposed read-only characterization protocol

**Not executed.** All live testing requires explicit authorization, confirmed safe enclosure, electrical safety, network isolation and verified target identity.

## What is common to all four

- Target is the single confirmed D40f-G9 at its current LAN address. No scan, no subnet sweep, no other device is contacted.
- Every request is an HTTP `GET` with no body. No `POST`, `PUT`, `DELETE`, `OPTIONS` or `HEAD`.
- No pairing, no PIN, no credential, no token, no authentication attempt.
- No firmware, USB, partition, power, input or settings action, in either direction.
- Raw responses go to ignored local storage; only allowlisted non-identifying fields are ever published.

## N-014 - Metadata field discovery

| Field | Detail |
| --- | --- |
| Request | One `GET https://<host>:7345/state/device/deviceinfo`, header `Accept: application/json`, no body, certificate verification disabled (the device serves a self-signed certificate) |
| Why read-only | `GET` on a metadata endpoint already used for the recorded baseline; the endpoint reports state and takes no parameters |
| Cannot | Change any setting, input, power state, app, pairing state or firmware; write anything to the device |
| Expected failure | TLS handshake error, timeout, `404`, or non-JSON body |
| Answers | Whether the firmware exposes model or chipset fields beyond those already recorded, in particular a chipset field that corroborates the platform string |
| Limitation if not performed | Platform identification remains uncorroborated |

## N-015 - Cast metadata read

| Field | Detail |
| --- | --- |
| Request | One `GET http://<host>:8008/setup/eureka_info`, no body |
| Why read-only | `GET` on the documented metadata endpoint; reports build, cast revision, uptime and setup state |
| Cannot | Same as above; this endpoint is a status reader |
| Expected failure | Connection reset, empty body, non-JSON |
| Answers | Whether the cast stack version and setup state still match the recorded baseline |
| Limitation if not performed | The cast build stays as recorded on 2026-12-07 with no cross-check |

## N-016 - Unexplained ports

| Field | Detail |
| --- | --- |
| Request | One `GET http://<host>:9000/` and one `GET https://<host>:8443/`. Path `/` only; no path guessing, no fuzzing, no authentication |
| Why read-only | A single `GET` per already-known open port, with no body and no credential; it observes whether the listener speaks HTTP or TLS at all |
| Cannot | Log in, enumerate content, exploit, pair, or modify anything |
| Expected failure | Connection accepted but no HTTP response, TLS error, empty response, `404`, or `403` |
| Answers | What those two ports actually are - HTTP, TLS, or something else - which no record currently explains |
| Limitation if not performed | The two ports stay unexplained until a shell exists, which is a much larger gate |

## N-017 - Uptime series

| Field | Detail |
| --- | --- |
| Request | Ten `GET http://<host>:8008/setup/eureka_info` samples, thirty seconds apart, about five minutes total. No reboot is induced |
| Why read-only | Repeated status reads only; the sampling interval is chosen so the set is not woken or altered |
| Cannot | Reboot, power off, change input, or hold a connection open |
| Expected failure | A partial series, a timeout part-way, or an uptime field that is absent |
| Answers | Whether uptime increases monotonically, and whether the set sleeps or restarts between samples |
| Limitation if not performed | Sleep and reboot behaviour stay indistinguishable, which weakens any later boot-time reasoning |

## Authorization record

Record approved test identifiers, verified target identity and safe operating conditions privately before execution. This public protocol does not grant authorization.

## If something unexpected happens

Execution stops at the first unexpected response - an authentication prompt, a redirect, a payload larger than 256 KiB, or anything that looks like a state change. The result is recorded as NOT OBSERVED with the error class, and no retry or variation is attempted without a new approval.

## Status

All four are unrun. They appear in the [test catalog](test-catalog.md) as proposed tests N-014 to N-017.
