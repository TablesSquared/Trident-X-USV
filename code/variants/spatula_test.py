import time
from marlin import Robot, Thruster, Servo, IMU, RadioBeacon

# Sensor Ports
IMU_PORT = "S1"
RADIOBEACON_PORT = "S6"

# Spatula Servo Ports
SPAT = "M8"
SPAT2 = "M1"

# Thruster Ports
FRONTPROP1 = "M7"  # Left
FRONTPROP2 = "M2"  # Right
BACKPROP1 = "M6"
BACKPROP2 = "M5"

# Speed Settings
SERVO_SPEED = 500
THRUSTER_SPEED = 500

robot = Robot()

robot.configure(
    sensors={
        IMU_PORT: IMU,
        RADIOBEACON_PORT: RadioBeacon,
    },
    effectors={
        SPAT: Servo,
        SPAT2: Servo,
        FRONTPROP1: Thruster,
        FRONTPROP2: Thruster,
        BACKPROP1: Thruster,
        BACKPROP2: Thruster,
    },
)


def initialize(robot):
    time.sleep(0.5)

    print("Robot Initialized")
    print("Battery:", robot.battery_voltage, "V")

    # Configure Servos
    robot.servo(SPAT).set_speed(SERVO_SPEED)
    robot.servo(SPAT2).set_speed(SERVO_SPEED)

    # Configure Thrusters
    robot.thruster(FRONTPROP1).set_speed(THRUSTER_SPEED)
    robot.thruster(FRONTPROP2).set_speed(THRUSTER_SPEED)
    robot.thruster(BACKPROP1).set_speed(THRUSTER_SPEED)
    robot.thruster(BACKPROP2).set_speed(THRUSTER_SPEED)

    # Starting Positions
    robot.servo(SPAT).angle(180)
    robot.servo(SPAT2).angle(0)

    print("Ready")


def autonomous(robot):
    print("Autonomous Mode")

    while robot.running:

        # Beacon code can be added here later
        beacon = robot.radiobeacon(RADIOBEACON_PORT).read()

        if beacon:
            pass

        time.sleep(0.02)


def driver(robot):
    print("Driver Mode")

    left_spat_down = False
    right_spat_down = False

    last_print = time.time()

    while robot.running:

        # Joystick Controls
        back_left = robot.controller.joystick("ONE").value
        back_right = robot.controller.joystick("THREE").value
        front_left = robot.controller.joystick("TWO").value
        front_right = robot.controller.joystick("FOUR").value

        # Thrusters
        robot.thruster(BACKPROP1).set_duty(back_left)
        robot.thruster(BACKPROP2).set_duty(back_right)
        robot.thruster(FRONTPROP1).set_duty(front_left)
        robot.thruster(FRONTPROP2).set_duty(front_right)

        # Left Spatula (Y)
        if robot.controller.button("Y").is_down:

            robot.servo(SPAT).angle(0)

            if not left_spat_down:
                print("Left Spatula Down")
                left_spat_down = True

        else:

            robot.servo(SPAT).angle(180)

            if left_spat_down:
                print("Left Spatula Up")
                left_spat_down = False

        # Right Spatula (A)
        if robot.controller.button("A").is_down:

            robot.servo(SPAT2).angle(180)

            if not right_spat_down:
                print("Right Spatula Down")
                right_spat_down = True

        else:

            robot.servo(SPAT2).angle(0)

            if right_spat_down:
                print("Right Spatula Up")
                right_spat_down = False

        # Both Spatulas (X)
        if robot.controller.button("X").is_down:
            robot.servo(SPAT).angle(0)
            robot.servo(SPAT2).angle(180)

        # Sensor Readings Every Second
        if time.time() - last_print >= 1:

            imu_reading = robot.imu(IMU_PORT).read()
            print("IMU:", imu_reading)

            beacon_reading = robot.radiobeacon(RADIOBEACON_PORT).read()
            print("Beacon:", beacon_reading)

            last_print = time.time()

        time.sleep(0.02)


robot.run(
    initialize=initialize,
    autonomous=autonomous,
    driver=driver,
)