"""v1.5 lower-feedback profile. No actuator or map changes."""
STABLE=dict(family=0,lead=.02,speed_factor=.9,scaled=True,max_command=12.,steering_slew=3.)
PROFILES={'stable':dict(STABLE),'reserve':dict(STABLE)}
