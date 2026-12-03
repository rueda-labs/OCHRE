# Project Context

Fork of NREL OCHRE (`ochre-nrel`) used for HEMS research. HEMS code lives in `hems/`; `ochre/` is not modified.

## Objective
Residential energy management with MPC (CVXPY): cost, thermal comfort, DERs. Flexibility estimation for a DSO (reliable deliverable flexibility, not just physical capacity) is a separate project and out of scope here.

## Decisions (owner)
- OCHRE is only a generator and validator of RC models; it is not the closed-loop plant.
- RC models as discrete A/B matrices, at several time steps (5, 10, 15 min).
- First MPC: HVAC (heating) only, linear constraints, no MILP. Objective: price x consumption plus comfort (setpoint - temperature).
- Start with one house (simparc `results/1`), then extend.
- Language: code, docs, commits in English; discussion with the owner in Spanish.
- GitFlow: branch `feature/NNN-short-name` from `develop`; PRs target `develop`, never `main`.

## Verified facts
- Input houses: `../simparc-r-simulator/results/<n>/` (n = 1..20) with `built.xml`, `stochastic.csv`, `run/in.xml`, `run/in.schedules.csv`, EnergyPlus results. Weather: `../simparc-r-simulator/weather/`; house 1 used `st-jovite_2023-01-01_000005.epw`.
- House 1: heat pump (electric) heating, Quebec weather.
- OCHRE rejects `built.xml` of house 1 (vented attic without `VentilationRate`: "Cannot parse Attic infiltration rate"). `run/in.xml` contains `VentilationRate`.
- `Envelope` (`ochre/Models/Envelope.py`) extends `RCModel` -> `StateSpaceModel`: continuous `A_c`, `B_c`, `C`, `D`, `state_names`, `input_names`, `reduce_model(...)`, `to_discrete(time_res)` (`ochre/Models/StateSpaceModel.py`).
- Envelope inputs include outdoor/ground temperatures and heat gains (zone and surfaces); solar, infiltration and internal gains are computed by OCHRE at each step.

## Environment
- `uv venv --python 3.12 .venv`, then `uv pip install -e .` and `uv pip install "pyarrow>=15,<20"` (newer pyarrow needs NumPy 2 and breaks `import ochre`, which pins numpy ~=1.26).
- HEMS package: `uv pip install -e "hems[dev]"` (re-run `uv pip install "pyarrow>=15,<20"` afterwards if pyarrow gets upgraded). Tests: `.venv/bin/python -m pytest hems`.
- `hems/` has its own `pyproject.toml` (hatchling, src layout in `hems/src/hems/`); it needs `ignore-vcs = true` and `!hems/src/` in the root `.gitignore`, because the root `.gitignore` ignores `src/`.
- CVXPY is not installed yet (new dependency; needs approval when the MPC story starts).
