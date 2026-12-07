# Decisions

Dated decisions and the alternatives that were rejected. Newest first.

## 2026-12-06: HACS action still ignores brands, and no longer license

The Marketplace catalog accepts no ignored HACS action checks (contributors
docs, `marketplace/guides/catalog.md` and
`marketplace/reference/validation.md`). The `brands` check passes when the
integration ships `custom_components/btsensors/brand/icon.png`, which Home
Assistant reads since 2026.3, or when the domain is listed in
`home-assistant/brands`. Neither is true, and the icon is artwork for the
owner to supply: custom integrations must not use Home Assistant branded
images (`core/integrations/brands.md`), and nothing in this repository can
stand in for one. The ignore stays until a 256 by 256 pixel `brand/icon.png`
lands, with an optional 512 by 512 `icon@2x.png`; see `backlog.md`.

The `license` ignore on branches other than `main`, from the 2026-09-04
entry, is gone. The HACS license check reads the repository license from the
GitHub API, which reports Apache-2.0 whichever branch runs it, and the `main`
runs already pass that check.
Rejected: drawing a placeholder icon, which the Marketplace would show as the
face of the integration.

## 2026-11-23: Test harness is pytest-homeassistant, pinned with core

`pytest-homeassistant-custom-component` stopped at 0.13.375 (core 2026.10.4)
and its README points to `pytest-homeassistant`, which home-assistant/core now
publishes itself. Core 2026.11 aliases httpx to httpx2 at import, which the old
harness cannot load, so the suite moved to `pytest-homeassistant[bluetooth]`
2026.11.1 alongside `homeassistant==2026.11.1`. The harness pins the exact
core version, so the two are pinned to the same version and bumped together.
The `bluetooth` extra replaces the hand-kept `aiousbwatcher` and `serialx`
pins and adds `aiohasupervisor`, which core 2026.11 imports through
`components.usb`; see `docs/operations.md`. Pytest config follows the harness
README (`-p no:respx`, `pythonpath`). The test count is unchanged at 18.
Rejected: staying on core 2026.10 with the old harness, which has no future
releases; keeping the separate USB pins, which would conflict with the extra's
exact pins on the next Dependabot bump.

## 2026-10-08: Minimum Home Assistant is 2026.10.0, schemas use probatio

Core 2026.10 types flow, service and websocket schemas as probatio, so the
voluptuous schemas failed mypy (developer blog 2026-09-30, "Probatio is our
validation engine"). The integration now imports `probatio` directly, as core
does; runtime behavior is unchanged because core has validated with probatio
since 2026.9. The suite runs on core 2026.10.0 and `hacs.json` follows the
tested core. The manifest declares `govee-ble` and `PySwitchbot` as minimum
versions, because core depends on both and hassfest rejects an exact pin of a
core dependency; `PySwitchbot==2.4.1` also conflicted with core's 2.9.0. The
test environment pins core's versions (`govee-ble` 1.4.0, `PySwitchbot` 2.9.0),
so the newer `govee-ble` 1.5.1 waits until core adopts it. Rejected: aliasing
`probatio as vol`, which core's lint config bans.

## 2026-09-03: quality_scale.yaml honesty policy

`custom_components/btsensors/quality_scale.yaml` is kept as an honest
snapshot of a freshly scaffolded integration, not an aspirational claim.
Most Silver, Gold, and Platinum rules are marked `todo`. A rule is only
moved to `done` once it is actually implemented and, where applicable,
covered by a test; see `tests/test_parsers.py` for the start of that
coverage. The alternative, marking rules `done` ahead of the work to
signal an intended quality target, was rejected because it would make the
file useless as a status check for CI or a future contributor.

## 2026-09-03: do not reimplement vendor decoding

For Govee and SwitchBot devices, this integration wraps the same
`govee-ble` and `PySwitchbot` libraries Home Assistant core's own
`govee_ble` and `switchbot` integrations use, rather than writing new
decoders. The alternative, an independent decoder per vendor, was
rejected: it would duplicate already-tested code and diverge from core's
behavior over time as those libraries are updated for new firmware.

## 2026-09-03: no guessed SP630E control protocol

`light.py` does not send control commands to the Sperll SP630E LED
controller. No publicly verified byte-level GATT write protocol for this
exact model could be found as of August 2026; the closely related
SP110E/SP108E controllers have some community reverse-engineering, but
nothing found clearly generalizes to the SP630E's firmware. The
alternative, sending best-guess command bytes based on the related
models, was rejected because it risks corrupting a user's real hardware
configuration or producing undefined behavior. See
`docs/sp630e_protocol.md` for what is needed to change this.

## 2026-09-04: HACS brands check ignored, copyright rule off

The integration ships no brand assets and is not listed in
`home-assistant/brands`, so the HACS action ignores that check (license only
on feature branches, where HACS cannot read it). Ruff 0.16.5 promoted
`CPY001` (missing copyright header) into `select = ["ALL"]`; the files carry no
header by choice, so the rule is ignored rather than adding boilerplate to
every module.

