"""Native benchmark launcher with the same fixed settings as the ROS adapter."""
from pathlib import Path
import sys,argparse,subprocess
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from faisal_obs_attack.attack_profiles import PROFILES
p=argparse.ArgumentParser();p.add_argument('--profile',choices=PROFILES,default='stable')
a,extra=p.parse_known_args();c=PROFILES[a.profile]
cmd=[sys.executable,str(ROOT/'validation/validate_gym.py'),'--mode','policy','--plan-prefix','attack',
     '--family',str(c['family']),'--lead',str(c['lead']),'--speed-factor',str(c['speed_factor']),
     '--scaled-steering','--direct-input','speed','--slew-rate',str(c['steering_slew']),
     '--max-speed',str(c['max_command']),'--lateral-accel','10','--accel-ramp','8','--braking','7']
raise SystemExit(subprocess.call(cmd+extra))
