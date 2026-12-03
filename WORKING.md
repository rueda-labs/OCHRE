# Working

Branch: `feature/001-rc-extraction` (from `develop`; PRs target `develop`).

## Story
As a HEMS researcher, I want the discrete A/B matrices of the RC model of one simparc house at 5, 10 and 15 min, validated by RMSE against OCHRE, so that I can trust them as the basis for an MPC.

## Acceptance criteria
- [ ] Given simparc house 1, when its processed HPXML and schedule are loaded in OCHRE, then a dwelling is created without errors.
- [ ] Given the loaded dwelling, when I request the discretization at 5, 10 and 15 min, then I get A/B matrices with state and input names, and shapes consistent with the number of states.
- [ ] Given a discretized RC model driven by the inputs OCHRE used, when I simulate it, then the indoor temperature stays within an agreed RMSE of OCHRE's own result at each time step.

## Plan
- Load house 1 with its processed files and the simulator weather (`st-jovite_2023`).
- Extract the envelope model with state and input names.
- Discretize at 5, 10 and 15 min.
- Simulate the discrete RC with OCHRE's inputs and compare indoor temperature.
- Document which inputs (weather, gains) the MPC will later need to provide.

## Out of scope
- MPC and CVXPY, flexibility, the other 19 houses, changes in `ochre/`, cooling and other equipment.

## Suggestions (your call)
- Use `run/in.xml` instead of `built.xml` (it includes the attic ventilation rate).
- Code in `hems/`, tests in their own directory.
- Measure RMSE first, then set the threshold (no evidence for a value yet).

## Progress
- Done: test 1 (`test_dwelling_loads_from_simparc_house_1`) green. `hems.load_house` loads `run/in.xml` + `run/in.schedules.csv` in OCHRE after normalizing siding, foundation wall insulation and heat pump HSPF/SEER on a temporary copy. `hems` is an installable package (`hems/pyproject.toml`, src layout).
- Approved test list: 1 `test_dwelling_loads_from_simparc_house_1` (done); 2 `test_discrete_matrices_at_5_10_15_min_have_consistent_shapes`; 3 `test_discrete_rc_reproduces_ochre_indoor_temperature_within_rmse`.
- Not done: tests 2 and 3. Normalizations are specific to house 1 (see `PROJECT_CONTEXT.md`).

## Open questions
- RMSE threshold for criterion 3 (measure first, then set).
- Normalization rules will need generalizing for the other houses (story 3), including weather per house.

## Next step
Run `/pair` and iterate on test 2 (A/B matrices at 5, 10 and 15 min).
