from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from obis_parser import OBIS


@dataclass(slots=True)
class Reading:
    value: str
    timestamp: datetime
    obis: OBIS


@dataclass(slots=True)
class Meter:
    mid: str
    name: str


@dataclass(slots=True, frozen=True)
class MeterProfile:
    """
    Meter setup metadata from the signed exportMeterProfile response.

    Intended for one-shot use at configuration/setup time, not the poll loop.
    """

    mid: str
    device_identifier: str | None  # meter's own serial (e.g. "1lgz..."), distinct from the session mid
    samplerate_s: int | None
    active: bool | None
    captured_obis: list[OBIS]


@dataclass(slots=True, frozen=True)
class MeterEntry:
    value: Decimal
    unit: int
    scaler: int
    status: int
    capture_time: datetime
    obis: OBIS
    signature: str

    @property
    def value_kwh(self) -> Decimal:
        return self.obis.scale_value(self.value, self.scaler, self.unit)


@dataclass(slots=True)
class TariffProfile:
    tid: str
    name: str


@dataclass(slots=True)
class FirmwareVersion:
    component: str
    version: str
    checksum: str


@dataclass(slots=True)
class LogEntry:
    record_number: int
    timestamp: datetime
    level: str
    vendor_id: str
    event_id: int
    outcome: str


@dataclass(slots=True)
class DeviceInfo:
    firmware_versions: list[FirmwareVersion]
    tariff_profiles: list[TariffProfile]
