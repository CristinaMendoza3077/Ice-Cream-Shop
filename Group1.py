import cyberpi as cpi
import mbuild
import time
import mbot2

#global variables
distance = 300
line = 15
last_line = -1
over_line = 0
hi_p = 15
lo_p = 3.75
task_complete = False
orders_made = 0
counter = 0


#wifi connection
ssid = "" // ommitted for privacy
pwd = "" // ommitted for privacy
topic1 = "/cup3"
topic2 = "/tally6"
message = cpi.wifi_broadcast.get(topic2)

#functions
def get_all_values(output=True):
    global line
    global distance
    global task_complete
    global last_line
    line = cpi.quad_rgb_sensor.get_line_sta(index=0)
    distance = cpi.ultrasonic2.get(index=1)

# Detecting the colors
def get_orders():
    global orders_made
    global counter
    
    # s4 = up and down movement
    # s3 = hand opening
    
    if  cpi.quad_rgb_sensor.is_color(color = "red", ch = "any", index = 1):
        #send message to other group about color
        cpi.mbot2.EM_stop(port = "all")
        for i in range (10):
            cpi.wifi_broadcast.set(topic1, "red")
        cpi.console.println("Sent: red")
        time.sleep(1)
        #pick up cup and bring it to other group
        mbot2.servo_set(150,"s4")
        time.sleep(1)
        mbot2.servo_set(115,"s3")
        time.sleep(1)
        mbot2.servo_set(150,"s4")
        time.sleep(1)
        cpi.mbot2.turn(-200, speed = 25)
        cpi.mbot2.drive_power(hi_p, -hi_p)
        
    elif cpi.quad_rgb_sensor.is_color(color = "green", ch = "any", index = 1):
        cpi.mbot2.EM_stop(port = "all")
        for i in range (10):
            cpi.wifi_broadcast.set(topic1, "green")
        cpi.console.println("Sent: green")
        time.sleep(1)
        #pick up cup and bring it to other group
        mbot2.servo_set(150,"s4")
        time.sleep(1)
        mbot2.servo_set(115,"s3")
        time.sleep(1)
        mbot2.servo_set(150,"s4")
        time.sleep(1)
        cpi.mbot2.turn(-200, speed = 25)
        cpi.mbot2.drive_power(hi_p, -hi_p)
        
    elif cpi.quad_rgb_sensor.is_color(color = "blue", ch = "any", index = 1):
        cpi.mbot2.EM_stop(port = "all")
        for i in range (10):
            cpi.wifi_broadcast.set(topic1, "blue")
        cpi.console.println("Sent: blue")
        time.sleep(1)
        #pick up cup and bring it to other group
        mbot2.servo_set(150,"s4")
        time.sleep(1)
        mbot2.servo_set(115,"s3")
        time.sleep(1)
        mbot2.servo_set(150,"s4")
        time.sleep(1)
        cpi.mbot2.turn(-200, speed = 25)
        cpi.mbot2.drive_power(hi_p, -hi_p)
    
    elif cpi.quad_rgb_sensor.is_color(color = "yellow", ch = "any", index = 1):
        cpi.mbot2.EM_stop(port = "all")
        counter = counter + 1
        if counter == 1:
            mbot2.servo_set(110,"s3")
            time.sleep(40)
            cpi.mbot2.forward(speed = 25, run_time = 2.5)
        elif counter == 2:
            cpi.mbot2.EM_stop(port = "all")
            cpi.console.println("Order delivered!")
            time.sleep(1)
            cpi.display.clear()
            mbot2.servo_set(50,"s3")
            cpi.mbot2.backward(speed = 50, run_time = 1)
            cpi.mbot2.turn(-200, speed = 25)
        elif counter == 3:
            cpi.mbot2.forward(speed = 25, run_time = 1)
            counter = 0
        time.sleep(0.1)

# Line following function
def drive_lines():
    global last_line
    global distance
    global task_complete
    global line
    
    cpi.console.println(line)
    distance = cpi.ultrasonic2.get(index=1)
    
    if line == 1 or line == 7:
        get_orders()
        cpi.mbot2.drive_power(hi_p, lo_p)
    elif line == 8 or line == 12:
        get_orders()
        cpi.mbot2.drive_power(lo_p, -hi_p)
    elif line == 14:
        get_orders()
        cpi.mbot2.drive_power(-lo_p, -hi_p)
    elif line == 6 or line == 3:
        get_orders()
        cpi.mbot2.drive_power(hi_p, -hi_p)
    elif line == 0:
        cpi.mbot2.drive_power(-hi_p, hi_p)
    elif line == 15:
        get_orders()
        cpi.mbot2.drive_power(hi_p, lo_p)

# Make the robot start while pressing A
cpi.console.println('Press A')
while not cpi.controller.is_press('a'):
    cpi.led.on(255,0,0)
    cpi.console.println('')
    cpi.led.on(0,255,0)
cpi.display.clear()
    
# Verify the connection of the wifi
cpi.display.show_label("WiFi:",12,0,0,0)
if not cpi.wifi.is_connect():
    cpi.display.show_label("WiFi: No Connect",12,0,0,0)
    cpi.wifi.connect(ssid,pwd)
    while not cpi.wifi.is_connect():
        cpi.display.show_label("Connecting..",12,0,20,1)
cpi.display.show_label("WiFi: Connected!\n",12,0,0,0)
time.sleep(1)
cpi.display.clear()

# Start with the robot's arm wide open
mbot2.servo_set(50,"s3")
mbot2.servo_set(150,"s4")
time.sleep(3)

# Iniciate the code
while not task_complete:
    get_all_values(output=True)
    drive_lines()
    get_orders()
    if task_complete:
        break
