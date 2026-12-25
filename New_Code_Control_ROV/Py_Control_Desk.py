import pygame
import time
import socket
import json
import math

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
counter = 0
deadzoneVal = .15
wait = .05
printTime = 3

def restartPygame():
    pygame.quit()

def connectController():
    while True:
        pygame.init()
        pygame.joystick.init()
        count = pygame.joystick.get_count()
        if count == 0:
            print("No controllers detected")
            restartPygame()
            input("type something once the controller is plugged in. ")
        else:
            print("Controller detected")
            global Xbox 
            Xbox = pygame.joystick.Joystick(0)
            Xbox.init()
            print("Controller connected")
            break

def connectSocket():
    global pi
    print("Connecting to pi")
    pi = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    pi.connect(("192.168.50.2", 5000))
    print("Connected to pi")

def deadzone(axis):
    if abs(axis) < deadzoneVal:
        return 0
    elif(axis > 0):
        axis = (axis - deadzoneVal)/(1 - deadzoneVal)
        return axis
    elif(axis < 0):
        axis = (axis + deadzoneVal)/(1 - deadzoneVal)
        return axis

def collectInputs():
    pygame.event.pump()
    lx = round(deadzone(Xbox.get_axis(0)), 2)
    ly = round(deadzone(-1*Xbox.get_axis(1)), 2)
    rx = round(deadzone(Xbox.get_axis(2)), 2)
    ry = round(deadzone(-1*Xbox.get_axis(3)), 2)
    ab = Xbox.get_button(0)
    bb = Xbox.get_button(1)
    xb = Xbox.get_button(2)
    yb = Xbox.get_button(3)
    lb = Xbox.get_button(4)
    rb = Xbox.get_button(5)
    input_dictionary = {
        "left_x": lx,
        "left_y": ly,
        "right_x": rx,
        "right_y": ry,
        "a_button": ab,
        "b_button": bb,
        "x_button": xb,
        "y_button": yb,
        "left_button": lb,
        "right_button": rb
    }
    return input_dictionary

def sendInputs(m):
    message = m
    json_message = json.dumps(message)
    data = json_message.encode("utf-8")
    try:      
        pi.send(data)
        if(counter == 0):
            print("Sent: ", message)
    except OSError:
        print("OS Error")

def finishProgram():
    pygame.quit()
    pi.close()

connectController()
connectSocket()
try:
    while True:
        try:
            inputs = collectInputs()
            sendInputs(inputs)
            time.sleep(wait)
        except pygame.error:
            print("Pygame Error")
            sendInputs(blank_inputs)
            connectController()
            time.sleep(wait)
        counter = counter + wait
        if(counter > printTime):
            counter = 0
except KeyboardInterrupt:
    finishProgram()