import datetime as dt
import re
import tempfile
from pathlib import Path

from ochre import Dwelling

# OCHRE has no material properties for Siding "none", which all simparc houses use.
_SIDING_REPLACEMENT = ("<Siding>none</Siding>", "<Siding>vinyl siding</Siding>")

# OCHRE only accepts these foundation wall insulation levels (common to all foundation types).
_FOUNDATION_WALL_R_OPTIONS = (5, 10, 13, 15)


def _snap_foundation_wall_insulation(hpxml):
    """Round non-zero foundation wall NominalRValue to the closest level OCHRE accepts.

    Assumes at most one non-zero insulation layer per wall (true for house 1).
    """
    def snap_layer(match):
        r_value = float(match.group(1))
        if r_value == 0:
            return match.group(0)
        closest = min(_FOUNDATION_WALL_R_OPTIONS, key=lambda option: abs(option - r_value))
        return f"<NominalRValue>{closest}</NominalRValue>"

    def snap_wall(match):
        return re.sub(r"<NominalRValue>([^<]*)</NominalRValue>", snap_layer, match.group(0))

    return re.sub(r"<FoundationWall>.*?</FoundationWall>", snap_wall, hpxml, flags=re.S)


# OCHRE only has multispeed parameters for these efficiencies (MSHP Heater / MSHP Cooler, 4 speeds).
_MSHP_EFFICIENCY_OPTIONS = {
    "HSPF": (8.2, 9.2, 9.5, 11.0, 13.0, 13.3, 14.0),
    "SEER": (13.0, 14.5, 16.0, 17.0, 20.0, 24.0, 29.3, 33.0),
}


def _snap_heat_pump_efficiency(hpxml):
    """Round HSPF and SEER values to the closest efficiency OCHRE has multispeed parameters for."""
    def snap(match):
        options = _MSHP_EFFICIENCY_OPTIONS[match.group("units")]
        closest = min(options, key=lambda option: abs(option - float(match.group("value"))))
        return f"{match.group('head')}{closest}{match.group('tail')}"

    pattern = (
        r"(?P<head><Units>(?P<units>HSPF|SEER)</Units>\s*<Value[^>]*>)"
        r"(?P<value>[^<]*)(?P<tail></Value>)"
    )
    return re.sub(pattern, snap, hpxml)


def load_house(house_dir, weather_file, time_res=dt.timedelta(minutes=5)):
    """Create an OCHRE Dwelling from a simparc result folder (processed HPXML and schedule in run/)."""
    house_dir = Path(house_dir)
    hpxml = (house_dir / "run" / "in.xml").read_text().replace(*_SIDING_REPLACEMENT)
    hpxml = _snap_foundation_wall_insulation(hpxml)
    hpxml = _snap_heat_pump_efficiency(hpxml)

    with tempfile.TemporaryDirectory() as tmp:
        hpxml_file = Path(tmp) / "in.xml"
        hpxml_file.write_text(hpxml)
        return Dwelling(
            name=house_dir.name,
            start_time=dt.datetime(2023, 1, 10),
            time_res=time_res,
            duration=dt.timedelta(days=1),
            hpxml_file=str(hpxml_file),
            hpxml_schedule_file=str(house_dir / "run" / "in.schedules.csv"),
            weather_file=str(weather_file),
            output_path=tmp,
        )
