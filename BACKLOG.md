## Context
HEMS research on top of OCHRE: reduced-order RC models of residences generated with simparc-r-simulator, used for a simple MPC (CVXPY).
Expensive decisions: MPC and RC time step (5, 10 or 15 min); how comfort is measured (setpoint - temperature); the RMSE threshold that validates the RC model; whether the code lives in this repo (`hems/`) or in a separate one.

## Backlog
1. [~] As a HEMS researcher, I want the discrete A/B matrices of the RC model of one simparc house at 5, 10 and 15 min, validated by RMSE against OCHRE, so that I can trust them as the basis for an MPC.
2. [ ] As a HEMS researcher, I want an MPC for the heating of that house that minimizes cost under a time-of-use (TOU) tariff plus the gap to the setpoint, so that I can see how cost and comfort trade off. Requires: #1
3. [ ] As a HEMS researcher, I want to repeat the matrix extraction, its RMSE validation and the MPC for the other 19 simparc houses, so that I can compare results across the fleet. Requires: #2
