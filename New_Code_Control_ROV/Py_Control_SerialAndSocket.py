import socket
import json
import serial
import time
import datetime

printSpeed = 60 #Number of packets sent per packet printed to terminal.
count = 0
socketTimeout = 0.25
startUpRest = 2
missingDataWait = 0.2
loop1 = 1
blank_inputs = {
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

def connectSocket():
    global receptor
    receptor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    receptor.bind(("0.0.0.0", 5000))
    receptor.settimeout(socketTimeout)
    print("Socket established")

def findNewestPacket():
    data, address = receptor.recvfrom(2048)
    try:
        cleared = 0
        while True:
            receptor.settimeout(.001)
            data, address = receptor.recvfrom(2048)
            if(cleared == 1):
                print("Clearing overflowing UDP packets")
            cleared = cleared + 1
    except socket.timeout:
        #No more packets to clear, the program can use the most recent packet.
        pass
    finally:
        receptor.settimeout(socketTimeout)
        return data

def readInputs():
    data = findNewestPacket()
    try:
        json_message = data.decode("utf-8")
        message = json.loads(json_message)
        return message
    except:
        print("Issue decoding UDP packet.")
        return blank_inputs

def finishProgram():
    receptor.close()
    try:
        ser.close()
    except:
        print("Issue closing Serial.")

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
    try:
        ser.write(bytesInputs)
        ser.flush()
        return True
    except:
        print("Issue sending packets.")
        return False

def connectSerial():
    active_port = "/dev/ttyACM0"
    global ser
    while loop1 == 1:
        try:
            ser = serial.Serial(active_port, 115200, timeout = 1, write_timeout = 0.1)
            loop1 = 2
        except:
            print("Trouble connecting to Serial.")
            input("Type something once Arduino is connected")
    print ("connected to port \"/dev/ttyACM0\"")
    time.sleep(startUpRest)
    ser.reset_input_buffer()
    ser.reset_output_buffer()
    loop1 = 1

def serialFailed():
    try:
        ser.close()
    except:
        pass
    connectSerial()

connectSocket()
try:
    connectSerial()
    while True:
        try:
            inputs = readInputs()
            sent = sendSerial(inputs)
            if(sent == False):
                serialFailed()
            if(count == 0):
                print(inputs)
        except socket.timeout:
            print("Stopped receiving data")
            inputs = blank_inputs
            print("Error #1.1")
            sent = sendSerial(inputs)
            if(sent == False):
                serialFailed()
        count = count + 1
        if(count >= printSpeed):
            count = 0
except KeyboardInterrupt:
    print("Program Stopped by Keyboard Interrupt. ")
finally:
    finishProgram()