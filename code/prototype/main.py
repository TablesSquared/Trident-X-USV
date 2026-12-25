from collections import deque
from statistics import median

from marlin import Robot, IMU, RadioBeacon, Thruster, Servo, Phase
import math
import time

"""
might need to call read everytime in the loop to get latest readings.
"""
robot = Robot()
print("Starting MARLIN robot program... ", robot.phase)

RIGHT = "M8"
LEFT = "M1"
IMU_PORT = "S6"
LORA_PORT = "S4"
robot.configure(
    sensors={IMU_PORT: IMU, LORA_PORT: RadioBeacon},
    effectors={RIGHT: Thruster, LEFT  : Thruster,},
    #M1 is the right thruster, M8 is the left thruster, and M2 is the servo for the claw.
)
print("Robot configuration complete. Link status:", robot.link_ok, "Battery voltage:", robot.battery_voltage)   


link = robot.link_ok
battery = robot.battery_voltage
left_stick_x = robot.controller.joystick("ONE")
left_stick_y = robot.controller.joystick("TWO")
right_stick_x = robot.controller.joystick("THREE")  
right_stick_y = robot.controller.joystick("FOUR")

global auto_calibration
auto_calibration = None  # Global variable to store calibration data

def auto_calibrate_compass(calibration_runtime_sec=15,speed=80):
    """
    Streams live magnetometer data to find min/max boundaries 
    without filling up the ESP32's memory.
    
    sensor_read_func: a function that returns (raw_x, raw_y)
    """
    print("Starting calibration. Rotate the robot slowly in a 360 circle...")
    robot.thruster(LEFT).set_duty(speed)
    robot.thruster(RIGHT).set_duty(-speed)

    # Initialize boundaries with the first sensor read
    start_x, start_y = robot.imu(IMU_PORT).read().mag_x, robot.imu(IMU_PORT).read().mag_y
    min_x = max_x = start_x
    min_y = max_y = start_y
    
    start_time = time.time()
    
    while (time.time() - start_time) < calibration_runtime_sec:
        x, y = robot.imu(IMU_PORT).read().mag_x, robot.imu(IMU_PORT).read().mag_y
        
        # Track boundaries on the fly
        if x < min_x: min_x = x
        if x > max_x: max_x = x
        if y < min_y: min_y = y
        if y > max_y: max_y = y
        
        time.sleep(0.05) # Sample rate ~20Hz
        
    # Calculate Hard-Iron Offsets
    offset_x = (max_x + min_x) / 2
    offset_y = (max_y + min_y) / 2
    
    # Calculate Soft-Iron Scale Factors
    avg_delta_x = (max_x - min_x) / 2
    avg_delta_y = (max_y - min_y) / 2
    avg_delta = (avg_delta_x + avg_delta_y) / 2
    
    scale_x = avg_delta / avg_delta_x if avg_delta_x != 0 else 1.0
    scale_y = avg_delta / avg_delta_y if avg_delta_y != 0 else 1.0
    
    print("Calibration complete!")
    return {
        "offset_x": offset_x, "offset_y": offset_y,
        "scale_x": scale_x, "scale_y": scale_y
    }

# --- 2. HEADING CALCULATION ---
def get_heading(read, cal):
    read = read()
    # Apply corrections
    cal_x = (read.mag_x - cal["offset_x"]) * cal["scale_x"]
    cal_y = (read.mag_y - cal["offset_y"]) * cal["scale_y"]
    
    # Compute heading in degrees
    heading = math.atan2(cal_y, cal_x) * 180 / math.pi
    if heading < 0:
        heading += 360
    #print("Raw heading:", heading, "degrees")
    return round(heading)


def scan(increment, range = 9):
    print("Scanning for strongest signal...")
    imu = robot.imu(IMU_PORT).read()
    radio = robot.radiobeacon(LORA_PORT).read()
    best_signal = None
    best_heading = None
    dict_heading_signal = {}
    previous_time = time.time()
    total_rotation = 0
    """
    Robot rotates in place to scan for the direction
    with the best signal strength.
    """
    while True:
        '''turn the robot in place'''
        robot.thruster(LEFT).set_duty(increment)
        robot.thruster(RIGHT).set_duty(-increment)

        imu = robot.imu(IMU_PORT).read()
        radio = robot.radiobeacon(LORA_PORT).read()
        print("RadioBeacon strength:", radio.rssi)
        if imu.ok and radio.ok:
            cur_time = time.time()
            dt = cur_time - previous_time
            previous_time = cur_time
            #calculate rotation based on gyro readings
            rotation = imu.gyro_z * dt
            total_rotation += rotation

            heading = get_heading(robot.imu(IMU_PORT).read, auto_calibration)

            '''if heading is not None:
                if heading not in dict_heading_signal:
                    dict_heading_signal[heading] = []
                dict_heading_signal[heading].append(radio.rssi)
                
                if len(dict_heading_signal[heading]) == range:
                    filtered_signal = median(dict_heading_signal[heading])
                    if best_signal is None or filtered_signal > best_signal:
                        best_signal = filtered_signal
                        best_heading = heading
                        print("Best signal:", best_signal)
                        print("Best heading:", best_heading)'''

            if heading < 0:
                heading += 360
            #check radio signal strength and update best signal and direction if necessary
            if best_signal is None or radio.rssi > best_signal:
                best_signal = radio.rssi
                best_heading = heading
                print("New best signal:", best_signal)
                print("Best Heading:", best_heading)


            #detects a full rotation
            if abs(total_rotation) >= 360:
                print("FULL TURN DETECTED!")
                break
        else:
            print("IMU or RadioBeacon readings not OK. Skipping this iteration.")
        time.sleep(0.01)

    robot.thruster(LEFT).set_duty(0)
    robot.thruster(RIGHT).set_duty(0)
    #print("Radio packets received:", radio.rx_count)
    if best_heading is None:
        print("No valid beacon signal found.")
        return None, None
    #pause for a second to allow the robot to stabilize after the scan
    time.sleep(1)
    return best_signal, best_heading


def turn_to_direction(target_heading, increment=90, tolerance=5):
    print("Turning to direction:", target_heading)
    slowdown_angle = 30       # Start slowing down within 30 degrees
    min_increment = 75        # Minimum turning thrust
    brake_duty = 85           # Counter-steering thrust
    brake_rate = 10            # Start braking above this angular speed
    settle_rate = 5           # Acceptable angular speed at target
    while True:
        imu = robot.imu(IMU_PORT).read()
        if not imu.ok:
            continue
        current_heading = get_heading(robot.imu(IMU_PORT).read, auto_calibration)
        if current_heading < 0:
            current_heading += 360
        diff = (target_heading - current_heading + 180) % 360 - 180
        gyro_z = imu.gyro_z


        if abs(diff) <= tolerance and abs(gyro_z) <= settle_rate:
            break

        if abs(diff) <= slowdown_angle and abs(gyro_z) > brake_rate:
            # Oppose the current rotation.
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
            duty = max(
                min_increment,
                increment * abs(diff) / slowdown_angle
            )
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


def move(speed=50, distance=-90):
    print("Moving forward with speed:", speed)
    '''
    moves forward until the signal strength drops below a certain threshold
    '''
    radio = robot.radiobeacon(LORA_PORT).read()
    print(radio.rssi>distance)
    while radio.rssi > distance:
        robot.thruster(LEFT).set_duty(speed)
        robot.thruster(RIGHT).set_duty(speed)
        radio = robot.radiobeacon(LORA_PORT).read()
        time.sleep(0.1)
    robot.thruster(LEFT).set_duty(0)
    robot.thruster(RIGHT).set_duty(0)

def initialize(robot):
    print("Initializing robot...")
    pass


def autonomous(robot):
    # MARLIN calls this once when the autonomous phase starts, so keep looping
    print("Starting autonomous phase...")
    #print("Facing:", get_heading(robot.imu(IMU_PORT).read, auto_calibration))
    while robot.running:
        if not link:
            print("Link is not OK. Stopping autonomous phase.")
            break
        
        imu = robot.imu(IMU_PORT).read()
        radio = robot.radiobeacon(LORA_PORT).read()
        '''
        if imu.ok:
            print("IMU readings:", imu)
        
        if radio.ok:
            print("RadioBeacon readings:", radio)
        '''

        best_signal, best_heading = scan(80, 9)
        print("Scan complete. Best signal:", best_signal)
        print("Best heading:", best_heading)
        print("signal strength:", radio.rssi)
        turn_to_direction(best_heading, increment=100, tolerance=5)
        break
        #move(speed=100, distance=-100)


        # rssi == Signal strength, negative, and closer to zero is stronger.
        if radio.ok and radio.beacon_id == 7 and radio.rssi > -90:
            #activate component when near beacon 7
            print("Near beacon 7")

        pass


def driver(robot):
    # MARLIN calls this once when the driver phase starts, so keep looping until
    # the phase ends. Add your driver-controlled code inside the loop.
    global auto_calibration
    while robot.running:
        if not link:
            print("Link is not OK. Stopping driver phase.")
            break
        if (left_stick_y.value > 0.1 or left_stick_y.value < 0.1):
            robot.thruster(LEFT).set_duty(left_stick_y.value + left_stick_x.value)
            robot.thruster(RIGHT).set_duty(left_stick_x.value - left_stick_y.value)
        
        if robot.controller.button("X").is_down:
            auto_calibration = auto_calibrate_compass(calibration_runtime_sec=10, speed=80)
            print("Auto-calibration results:", auto_calibration)

        
       

robot.run(initialize=initialize, autonomous=autonomous, driver=driver)
