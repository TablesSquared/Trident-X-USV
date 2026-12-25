"""Simulated stand-in for the MARLIN Python SDK, used only to exercise main.py's algorithms offline.

This is NOT the official SDK. It reproduces only the interface main.py uses (Robot, IMU, RadioBeacon,
Thruster, controller joysticks and buttons) on top of a simple yaw model. Every physical constant
below is an ASSUMPTION chosen for plausibility, not a measured property of the robot.

Time is simulated: main.py's `time.time()` and `time.sleep()` are redirected to SimClock (see
test_prototype.py), and the physics advances only when the program sleeps.
"""
import math
import random

# ---- Assumed model parameters ([A] in the documentation) -------------------------------------
YAW_RATE_PER_DUTY = 0.9   # deg/s of steady yaw per unit of (RIGHT - LEFT)/2 duty; 100 duty -> 90 deg/s
YAW_TIME_CONSTANT = 0.3   # s, first-order lag between thrust and yaw rate
EARTH_FIELD = 40.0        # arbitrary magnetometer units
HARD_IRON = (12.0, -7.0)  # magnetometer offsets the calibration must remove
SOFT_IRON = (1.25, 0.85)  # per-axis gains the calibration must equalise
MAG_NOISE = 0.4
GYRO_NOISE = 0.5          # deg/s
RSSI_PEAK = -60.0         # dBm when facing the Beacon
RSSI_DEPTH = 12.0         # dB drop when facing away (directional receiver at the bow)


class SimClock:
    def __init__(self):
        self.t = 0.0
        self.world = None

    def time(self):
        return self.t

    def sleep(self, dt):
        steps = max(1, int(dt / 0.002))
        for _ in range(steps):
            self.t += dt / steps
            if self.world:
                self.world.step(dt / steps)


class World:
    # [cheesecake] prototype wiring; test_competition.py overrides LEFT_PORT
    LEFT_PORT, RIGHT_PORT = "M1", "M8"

    def __init__(self, heading=0.0, beacon_bearing=90.0, rssi_noise=2.0, seed=0, gyro_sign=1):
        # gyro_sign = +1: gyro_z is positive when the compass heading increases; -1: the opposite.
        # The real IMU's sign convention relative to atan2(mag_y, mag_x) is unknown ([U]).
        self.gyro_sign = gyro_sign
        self.heading = heading          # deg, compass heading of the bow
        self.rate = 0.0                 # deg/s
        self.duty = {self.LEFT_PORT: 0.0, self.RIGHT_PORT: 0.0}
        self.beacon_bearing = beacon_bearing
        self.rssi_noise = rssi_noise
        self.rng = random.Random(seed)

    def step(self, dt):
        # RIGHT forward and LEFT reverse turns towards increasing heading, matching
        # turn_to_direction() in main.py.
        target = YAW_RATE_PER_DUTY * (self.duty[self.RIGHT_PORT] - self.duty[self.LEFT_PORT]) / 2
        self.rate += (target - self.rate) * dt / YAW_TIME_CONSTANT
        self.heading = (self.heading + self.rate * dt) % 360


class _Reading:
    def __init__(self, **kw):
        self.__dict__.update(kw)
        self.ok = True


class IMU:
    def __init__(self, world):
        self.world = world

    def read(self):
        w = self.world
        h = math.radians(w.heading)
        mx = EARTH_FIELD * math.cos(h) * SOFT_IRON[0] + HARD_IRON[0] + w.rng.gauss(0, MAG_NOISE)
        my = EARTH_FIELD * math.sin(h) * SOFT_IRON[1] + HARD_IRON[1] + w.rng.gauss(0, MAG_NOISE)
        return _Reading(mag_x=mx, mag_y=my, gyro_z=w.gyro_sign * w.rate + w.rng.gauss(0, GYRO_NOISE))


class RadioBeacon:
    def __init__(self, world):
        self.world = world

    def read(self):
        w = self.world
        off = math.radians(w.heading - w.beacon_bearing)
        rssi = RSSI_PEAK - RSSI_DEPTH * (1 - math.cos(off)) / 2 + w.rng.gauss(0, w.rssi_noise)
        return _Reading(rssi=rssi, beacon_id=7)


class Thruster:
    def __init__(self, world, port):
        self.world, self.port = world, port

    def set_duty(self, duty):
        self.world.duty[self.port] = float(duty)


class Servo:
    pass


class Phase:
    pass


class _Axis:
    def __init__(self):
        self.value = 0.0


class _Button:
    def __init__(self):
        self.is_down = False


class _Controller:
    def __init__(self):
        self.axes = {k: _Axis() for k in ("ONE", "TWO", "THREE", "FOUR")}
        self.buttons = {}

    def joystick(self, name):
        return self.axes[name]

    def button(self, name):
        return self.buttons.setdefault(name, _Button())


class Robot:
    world = World()  # replaced by the test harness before each test

    def __init__(self):
        self.phase = "SIMULATION"
        self.link_ok = True
        self.battery_voltage = 7.4
        self.controller = _Controller()
        self.running = True
        self.ticks_left = None  # if set, `running` turns False after this many reads

    def configure(self, sensors, effectors):
        self.sensors, self.effectors = sensors, effectors

    def imu(self, port):
        return IMU(Robot.world)

    def radiobeacon(self, port):
        return RadioBeacon(Robot.world)

    def thruster(self, port):
        return Thruster(Robot.world, port)

    def run(self, initialize=None, autonomous=None, driver=None):
        # The harness calls the phase functions directly; importing main.py must not start a match.
        self.callbacks = dict(initialize=initialize, autonomous=autonomous, driver=driver)
