"""Real BLE advertisements captured via Home Assistant Bluetooth proxies.

Used as ground truth for parser tests: each entry pairs a raw capture
with the manually-verified identity of the device (see
docs/device_identification.md for how each was identified). Keeping real
captures as fixtures is also the mechanism this integration relies on for
"dynamically test to see if raw values map properly" -- a contributor
adds a new capture here, writes/adjusts a parser, and the test suite
proves the decode against real bytes rather than a hand-built payload.
"""

from __future__ import annotations

from dataclasses import dataclass

from bleak.backends.device import BLEDevice
from habluetooth import BluetoothServiceInfoBleak


@dataclass(frozen=True, slots=True)
class Capture:
    label: str
    name: str
    address: str
    rssi: int
    manufacturer_data: dict[int, str]  # company id -> hex string
    service_data: dict[str, str]  # uuid -> hex string
    service_uuids: list[str]
    source: str


CAPTURES: tuple[Capture, ...] = (
    Capture(
        "switchbot_meter_1",
        "AA:BB:CC:00:00:01",
        "AA:BB:CC:00:00:01",
        -85,
        {2409: "aabbcc0000018a0e039c4200"},
        {"0000fd3d-0000-1000-8000-00805f9b34fb": "77c0e4"},
        [],
        "AA:BB:CC:00:FF:02",
    ),
    Capture(
        "run_chicken_t80",
        "T-80",
        "AA:BB:CC:00:00:08",
        -93,
        {43521: "00000000aabbcc000008"},
        {},
        [],
        "AA:BB:CC:00:FF:02",
    ),
    Capture(
        "unidentified_wsbr",
        "wSBR",
        "AA:BB:CC:00:00:09",
        -90,
        {1939: "671b24bab85943058f3dcff1df7d9d63"},
        {},
        [],
        "AA:BB:CC:00:FF:02",
    ),
    Capture(
        "govee_h5074",
        "Govee_H5074_000A",
        "AA:BB:CC:00:00:0A",
        -40,
        {
            76: "0215494e54454c4c495f524f434b535f48575075f2ffc2",
            60552: "006909c1133002",
        },
        {},
        ["0000ec88-0000-1000-8000-00805f9b34fb"],
        "AA:BB:CC:00:FF:01",
    ),
    Capture(
        "switchbot_curtain",
        "AA:BB:CC:00:00:03",
        "AA:BB:CC:00:00:03",
        -41,
        {2409: "aabbcc000003260b0012048151"},
        {"0000fd3d-0000-1000-8000-00805f9b34fb": "7bc0d1001204"},
        [],
        "AA:BB:CC:00:FF:01",
    ),
    Capture(
        "switchbot_meter_2",
        "AA:BB:CC:00:00:04",
        "AA:BB:CC:00:00:04",
        -64,
        {2409: "aabbcc000004cc0601831800"},
        {"0000fd3d-0000-1000-8000-00805f9b34fb": "7740c3"},
        [],
        "AA:BB:CC:00:FF:01",
    ),
    Capture(
        "switchbot_meter_3",
        "AA:BB:CC:00:00:02",
        "AA:BB:CC:00:00:02",
        -61,
        {2409: "aabbcc000002e20207992b00"},
        {"0000fd3d-0000-1000-8000-00805f9b34fb": "7700e4"},
        [],
        "AA:BB:CC:00:FF:01",
    ),
    Capture(
        "unidentified_nordic_tracker",
        "AA:BB:CC:00:00:05",
        "AA:BB:CC:00:00:05",
        -69,
        {89: "08604ca8c7000005f42d"},
        {},
        ["0000fee5-0000-1000-8000-00805f9b34fb"],
        "AA:BB:CC:00:FF:01",
    ),
    Capture(
        "windows_pc_x15wk",
        "X15-WK",
        "AA:BB:CC:00:00:07",
        -63,
        {6: "010920228b61ef69282ae589fd3ce9f62d5feb2245ce9f4fa92c68"},
        {},
        ["0000180a-0000-1000-8000-00805f9b34fb", "3e1d50cd-7e3e-427d-8e1c-b78aa87fe624"],
        "AA:BB:CC:00:FF:01",
    ),
    Capture(
        "sp630e_controller",
        "SP630E",
        "AA:BB:CC:00:00:06",
        -81,
        {20563: "1f10aabbcc000006"},
        {},
        ["0000e0ff-0000-1000-8000-00805f9b34fb"],
        "AA:BB:CC:00:FF:01",
    ),
)


def to_service_info(capture: Capture) -> BluetoothServiceInfoBleak:
    """Build a real BluetoothServiceInfoBleak from a Capture fixture."""
    device = BLEDevice(capture.address, capture.name, {})
    return BluetoothServiceInfoBleak(
        name=capture.name,
        address=capture.address,
        rssi=capture.rssi,
        manufacturer_data={
            company_id: bytes.fromhex(payload)
            for company_id, payload in capture.manufacturer_data.items()
        },
        service_data={
            uuid: bytes.fromhex(payload) for uuid, payload in capture.service_data.items()
        },
        service_uuids=capture.service_uuids,
        source=capture.source,
        device=device,
        advertisement=None,
        connectable=True,
        time=0.0,
        tx_power=None,
        raw=None,
    )
