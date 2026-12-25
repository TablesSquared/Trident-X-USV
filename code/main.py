from marlin import Robot, IMU, RadioBeacon, Thruster, Servo, Phase
import math
import time

robot = Robot()
print("Starting MARLIN robot program... ", robot.phase)

# Solid Flounder
'''
RIGHT = "M8"
RIGHT1 = "M1"
LEFT = "M5"
LEFT1 = "M4"
SERVO_L = "M6"
SERVO_R = "M7"
HOOK_L = "M3"
HOOK_R = "M2"

IMU_PORT = "S6"
LORA_PORT = "S5"
'''
#True Mackeral
RIGHT = "M8"
RIGHT1 = "M1"
LEFT = "M5"
LEFT1 = "M4"
SERVO_L = "M3"
SERVO_R = "M7"
HOOK_L = "M6"
HOOK_R = "M2"

IMU_PORT = "S6"
LORA_PORT = "S5"


robot.configure(
    sensors={IMU_PORT: IMU, LORA_PORT: RadioBeacon},
    effectors={RIGHT: Thruster, RIGHT1: Thruster, LEFT: Thruster, LEFT1: Thruster, SERVO_L: Servo, SERVO_R: Servo, HOOK_L: Servo, HOOK_R: Servo},
)
print("Robot configuration complete. Link status:", robot.link_ok,"Battery voltage:", robot.battery_voltage)

left_stick_x = robot.controller.joystick("ONE")
left_stick_y = robot.controller.joystick("TWO")
right_stick_x = robot.controller.joystick("THREE")
right_stick_y = robot.controller.joystick("FOUR")

auto_calibration = None


def get_heading(sample, cal):
    cal_x = (sample.mag_x - cal["offset_x"]) * cal["scale_x"]
    cal_y = (sample.mag_y - cal["offset_y"]) * cal["scale_y"]
    heading = math.atan2(cal_y, cal_x) * 180 / math.pi
    if heading < 0:
        heading += 360
    return round(heading)


def auto_calibrate_compass(calibration_runtime_sec=15, speed=80):
    print("Starting calibration. Rotate the robot slowly in a 360 circle...")
    robot.thruster(LEFT).set_duty(speed)
    robot.thruster(RIGHT).set_duty(-speed)

    first = robot.imu(IMU_PORT).read()
    min_x = max_x = first.mag_x
    min_y = max_y = first.mag_y

    start_time = time.time()
    while (time.time() - start_time) < calibration_runtime_sec:
        imu = robot.imu(IMU_PORT).read()
        if imu.ok:
            if imu.mag_x < min_x: min_x = imu.mag_x
            if imu.mag_x > max_x: max_x = imu.mag_x
            if imu.mag_y < min_y: min_y = imu.mag_y
            if imu.mag_y > max_y: max_y = imu.mag_y
        time.sleep(0.05)

    robot.thruster(LEFT).set_duty(0)
    robot.thruster(RIGHT).set_duty(0)

    offset_x = (max_x + min_x) / 2
    offset_y = (max_y + min_y) / 2
    avg_delta_x = (max_x - min_x) / 2
    avg_delta_y = (max_y - min_y) / 2
    avg_delta = (avg_delta_x + avg_delta_y) / 2
    scale_x = avg_delta / avg_delta_x if avg_delta_x != 0 else 1.0
    scale_y = avg_delta / avg_delta_y if avg_delta_y != 0 else 1.0

    print("Calibration complete!")
    return {
        "offset_x": offset_x, "offset_y": offset_y,
        "scale_x": scale_x, "scale_y": scale_y,
    }


def scan(increment, turns=1):
    """Rotate in place for `turns` full rotations; return (best_rssi, best_heading)."""
    print("Scanning for strongest signal...")
    best_signal = None
    best_heading = None
    previous_time = time.time()
    total_rotation = 0.0

    while True:
        imu = robot.imu(IMU_PORT).read()
        radio = robot.radiobeacon(LORA_PORT).read()

        if imu.ok and radio.ok and radio.rssi is not None:
            robot.thruster(LEFT).set_duty(increment)
            robot.thruster(RIGHT).set_duty(-increment)

            now = time.time()
            dt = now - previous_time
            previous_time = now
            total_rotation += imu.gyro_z * dt

            heading = None
            if auto_calibration is not None:
                heading = get_heading(imu, auto_calibration)

            if best_signal is None or radio.rssi > best_signal:
                best_signal = radio.rssi
                best_heading = heading
                print("New best signal:", best_signal, "Heading:", best_heading)

            if abs(total_rotation) >= 360 * turns:
                print("Full rotation detected.")
                break
        else:
            if not imu.ok:
                print("IMU not ok")
            elif not radio.ok:
                print("Radio not ok")
        time.sleep(0.01)

    robot.thruster(LEFT).set_duty(0)
    robot.thruster(RIGHT).set_duty(0)
    time.sleep(1)  # settle
    if best_heading is None:
        print("No valid beacon signal found.")
        return None, None
    return best_signal, best_heading


def turn_to_direction(target_heading, increment=90, tolerance=5):
    print("Turning to direction:", target_heading)
    slowdown_angle = 30
    min_increment = 75
    brake_duty = 85
    brake_rate = 10
    settle_rate = 5

    current_heading = None
    while True:
        imu = robot.imu(IMU_PORT).read()
        if not imu.ok or auto_calibration is None:
            time.sleep(0.02)
            continue

        current_heading = get_heading(imu, auto_calibration)
        diff = (target_heading - current_heading + 180) % 360 - 180
        gyro_z = imu.gyro_z

        if abs(diff) <= tolerance and abs(gyro_z) <= settle_rate:
            break

        if abs(diff) <= slowdown_angle and abs(gyro_z) > brake_rate:
            if gyro_z > 0:
                robot.thruster(LEFT).set_duty(-brake_duty)
                robot.thruster(RIGHT).set_duty(brake_duty)
            else:
                robot.thruster(LEFT).set_duty(brake_duty)
                robot.thruster(RIGHT).set_duty(-brake_duty)
            time.sleep(0.05)
            robot.thruster(LEFT).set_duty(0)
            robot.thruster(RIGHT).set_duty(0)
            time.sleep(0.05)
            continue

        if abs(diff) < slowdown_angle:
            duty = max(min_increment, increment * abs(diff) / slowdown_angle)
        else:
            duty = increment

        if diff > 0:
            robot.thruster(LEFT).set_duty(-duty)
            robot.thruster(RIGHT).set_duty(duty)
        else:
            robot.thruster(LEFT).set_duty(duty)
            robot.thruster(RIGHT).set_duty(-duty)
        time.sleep(0.01)

    robot.thruster(LEFT).set_duty(0)
    robot.thruster(RIGHT).set_duty(0)
    print("Turn complete. Current heading:", current_heading)


def move(speed=90, rssi_floor=-90):
    """Drive forward until RSSI drops below rssi_floor, or reads fail."""
    REVERSE_DURATION = 0.3  # seconds
    start = time.time()
    print("Moving forward with speed:", speed)
    radio = robot.radiobeacon(LORA_PORT).read()
    if not radio.ok or radio.rssi is None:
        print("Radio read failed before move.")
        return
    while radio.rssi > rssi_floor and robot.running:
        robot.thruster(LEFT).set_duty(speed)
        robot.thruster(RIGHT).set_duty(speed)
        radio = robot.radiobeacon(LORA_PORT).read()
        if not radio.ok or radio.rssi is None:
            break
        time.sleep(0.1)
    for i in range(REVERSE_DURATION * 10):
        robot.thruster(LEFT).set_duty(-100)
        robot.thruster(RIGHT).set_duty(-100)
        time.sleep(0.1)
    robot.thruster(LEFT).set_duty(0)
    robot.thruster(RIGHT).set_duty(0)
    return time.time() - start


def reverse(duration=1.0, speed=100):
    print("Reversing for", duration, "seconds at speed:", speed)
    robot.thruster(LEFT).set_duty(-speed)
    robot.thruster(RIGHT).set_duty(-speed)
    time.sleep(duration)
    robot.thruster(LEFT).set_duty(0)
    robot.thruster(RIGHT).set_duty(0)

def initialize(robot):
    robot.servo(SERVO_L).set_speed(270)
    robot.servo(SERVO_R).set_speed(270)
    pass

def autonomous(robot):
    global auto_calibration
    print("Starting autonomous phase...")

    # Calibrate once if needed (assumes robot can spin freely at start).
    if auto_calibration is None:
        auto_calibration = auto_calibrate_compass(calibration_runtime_sec=10, speed=80)

    while robot.running:
        turn_to_direction(0)  #face beacon
        duration = move(speed=50, rssi_floor=-90)  # move forward until signal drops
        #activate component
        reverse(duration=duration, speed=100)  # reverse for same duration

        break  # single-pass for now; remove to loop


def driver(robot):
    global auto_calibration
    while robot.running:
        if not robot.link_ok:
            print("Link is not OK. Stopping driver phase.")
            break

        x = left_stick_x.value
        y = left_stick_y.value
        up = right_stick_x.value

        if abs(y) > 0.1 or abs(x) > 0.1:
            robot.thruster(LEFT).set_duty(y + x)
            robot.thruster(LEFT1).set_duty(y + x)
            robot.thruster(RIGHT).set_duty(x - y)
            robot.thruster(RIGHT1).set_duty(y - x)
        else:
            robot.thruster(LEFT).set_duty(0)
            robot.thruster(LEFT1).set_duty(0)
            robot.thruster(RIGHT).set_duty(0)
            robot.thruster(RIGHT1).set_duty(0)
        if up > 10:
            robot.servo(SERVO_L).angle(0)
            robot.servo(SERVO_R).angle(180)
            print("joystick up")
        elif up < -10:
            robot.servo(SERVO_L).angle(180)
            robot.servo(SERVO_R).angle(0)
            print("joystick down")
        else:
            #print("joystick neutral")
            pass
        if robot.controller.button("X").is_down:
            robot.servo(HOOK_R).angle(0)
            print("button X pressed")
        if robot.controller.button("B").is_down:
            robot.servo(HOOK_R).angle(180)
            print("button B pressed")
        if robot.controller.button("UP").is_down:
            robot.servo(HOOK_L).angle(0)
            print("button UP pressed")
        if robot.controller.button("DOWN").is_down:
            robot.servo(HOOK_L).angle(180)
            print("button DOWN pressed")

        if robot.controller.button("LEFT_TRIGGER").is_down:
            auto_calibration = auto_calibrate_compass(
                calibration_runtime_sec=10, speed=80
            )
            print("Auto-calibration results:", auto_calibration)


robot.run(initialize=initialize, autonomous=autonomous, driver=driver)