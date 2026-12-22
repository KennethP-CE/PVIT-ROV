import socket
import json
import serial
import time
import datetime

def connectSocket():
    global receptor
    receptor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    receptor.bind(("0.0.0.0", 5000))
    receptor.settimeout(1)
    print("Socket established")

def readInputs():
    data, address = receptor.recvfrom(2048)
    json_message = data.decode("utf-8")
    message = json.loads(json_message)
    return message

def finishProgram():
    receptor.close()
    ser.close()

#check_port is not actually used in this program 12/21/2026.
def check_port(port):
    try:
        #try to connect to port (if so, return true)
        with serial.Serial(port, 115200, timeout=1, exclusive=True):
            return True
    except serial.SerialException:
        #if port doesn't connect, return false
        return False

def sendSerial(input_dictionary):
    jsonInputs = json.dumps(input_dictionary) + "\n" #Note this is for buffer
    bytesInputs = jsonInputs.encode("utf-8")
    ser.write(bytesInputs)
    ser.flush()

connectSocket()
try:
    active_port = "/dev/ttyACM0"
    ser = serial.Serial(active_port, 115200, timeout=1)
    print ("connected to port \"/dev/ttyACM0\"")
    time.sleep(2)
    ser.reset_input_buffer()
    while True:
        try:
            inputs = readInputs()
        except socket.timeout:
            print("Stopped receiving data")
            inputs = {
                "left_x": 0,
                "left_y": 0,
                "right_x": 0,
                "right_y": 0,
                "a_button": 0,
                "b_button": 0,
                "x_button": 0,
                "y_button": 0,
                "left_button": 0,
                "right_button": 0
            }
            print("Error #1.1")
            time.sleep(.2)
        print(inputs)
        sendSerial(inputs)
except KeyboardInterrupt:
    finishProgram()
finally:
    finishProgram()