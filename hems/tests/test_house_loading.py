from pathlib import Path

import pytest

from hems import load_house

SIMPARC = Path(__file__).resolve().parents[3] / "simparc-r-simulator"
HOUSE_1 = SIMPARC / "results" / "1"
WEATHER = SIMPARC / "weather" / "st-jovite_2023-01-01_000005.epw"


@pytest.mark.skipif(not HOUSE_1.exists(), reason="simparc results not available")
def test_dwelling_loads_from_simparc_house_1():
    dwelling = load_house(HOUSE_1, WEATHER)

    assert dwelling.envelope.nx > 0
    assert "T_LIV" in dwelling.envelope.output_names
