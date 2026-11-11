FAISAL LEVINE_OBS STABLE v1.5 — SIMULATOR CONTROLLER

This revision addresses the v1.4 high-speed steering oscillation seen in Faisal's
ROS log. That run reached 9m/s before alternating steering grew unstable. v1.4
native timing assumptions were insufficient for the laptop/ROS behavior.
The working baseline executable is unchanged byte-for-byte.

WHAT CHANGED
Default profile stable (reserve is an identical compatibility alias): scheduled
LQR family0 rather than2. At9m/s, cross-track gain2.084->.636, heading4.789->2.387,
slip2.483->.948. Positive yaw-rate damping is retained (.113->.116). This reduces
overcorrection rather than adding a delayed low-pass filter or restricting the
steering range. Planned dynamic steering feedforward and speed-scaled reference
remain; speed factor stays .9 and steering slew stays3rad/s.
An unused MAP guidance calculation is skipped in scaled mode, preserving exactly
the same output for identical family0 inputs. This saves command computation,
not transport latency. Extra telemetry records feedback errors and validity.
No map, physics, actuator, LiDAR clearance, race-monitor or scoring changes.
The old aggressive attack profile is no longer selectable in this revision.

RESULTS AND LIMITS
Native six-lap nominal result is around9.5s, zero contacts. Six laps with20ms
command delay plus doubled LiDAR noise passed; six laps with random10–20ms
command delivery also passed. Oldfamily2 collided under20ms delay. See
BENCHMARKS.txt for exact results and failure cases. ROS/laptop validation remains
necessary; do not treat native times as verified official times or safety proof.
30ms command delay, and variable20–30ms delivery, still produced collisions.
An experimental yaw/slip braking governor caused failures and is NOT enabled.
Its rejected implementation/logs are retained under validation for transparency.

INSTALL (stop old controller and simulator first)
unzip -o ~/Downloads/faisal_obs_stable_v1_5.zip -d ~/controller_ws/src/
source /opt/ros/jazzy/setup.bash
source ~/CIE-KFUPM-F1tenth-Autonomous-Racing-Competition/starter_ws/.venv/bin/activate
source ~/CIE-KFUPM-F1tenth-Autonomous-Racing-Competition/starter_ws/install/setup.bash
cd ~/controller_ws
colcon build --packages-select faisal_obs_attack --symlink-install

Terminal1, fresh levine_obs practice simulator:
bash ~/controller_ws/src/faisal_obs_attack/run_practice.sh sim
Terminal2, revised default steering:
bash ~/controller_ws/src/faisal_obs_attack/run_practice.sh controller
Verify startup says v1.5; profile=stable.

Fallback, after stopping the revised controller and resetting simulation:
bash ~/controller_ws/src/faisal_obs_attack/run_practice.sh baseline
Never run two /drive publishers. Official scored attempts must use organizer
launch/configuration and comply with the current round's speed/controller rules.
The helper sources ROS, official workspace and controller overlay and exports
CycloneDDS/domain42/localhost. COMPETITION_REPO can select another repo location.

Only exact released levine_obs is supported. Map/route/reference checksum checks
reject changed assets. This is not a planner for moved obstacles or a new map.
Live LiDAR uses its unchanged1.4m/s^2 braking assumption, raw close/front guards,
and swept body-heading rectangles. Sensor reception watchdog100ms, control
deadline50ms. Zero commanded speed cannot instantaneously stop a moving car.

Runtime: NumPy+ROS. Optimized dynamic single-track trajectory, scheduled dynamic
LQR and feedforward use the unchanged committee-pinned simulator commit
 ec3b1a4693ed20317e42e57a9454d94b824cec81
Physics10ms, controller20ms,819-beam LiDAR, original tire/actuator parameters.
Inverse-actuator speed setpoint cap12m/s, requested physical acceleration bounded
+/-8m/s^2, native actuator limits intact. Measured rear speed peaks~9m/s.
Simulation-only calibration; never transfer these commands unchanged to a real car.

Logs: ~/Downloads/faisal_race_logs/attack_stable_*.csv
New fields: heading_error,yaw_rate_error,slip_error,feedforward,feedback,state_valid.
Send the CSV and dashboard after testing3timedlaps. State_valid=false distinguishes
an invalid/missing state from a car actually located at(0,0).

CHECKS (inside package directory)
python -m unittest discover -s test -v
python validation/check_wiring.py
python validation/check_attack_wiring.py
With the exact pinned simulator installed:
python validation/validate_profiles.py --profile stable --laps 6 --seed 99
python validation/validate_profiles.py --profile stable --laps 6 --seed 202 --delay 2 --noise .02
python validation/validate_profiles.py --profile stable --laps 6 --seed 123 --delay 1 --jitter-steps 1
python validation/validate_profiles.py --profile stable --laps 3 --seed 123 --delay 1 --sensor-lag-steps 1
Jitter uses physics-step command delivery; sensor lag explicitly uses older
state+scan observations. This is a transport approximation, not actual ROS.
Any native collision fails a test, including the out lap. Official race-monitor
integration and hardware scheduling still require the user's ROS run.

Offline optimizer/gain-generation scripts and the converged dense plan remain
under validation. They require CasADi/IPOPT+SciPy; not runtime dependencies.
Rebuilding trajectories requires new checksums and complete revalidation.
