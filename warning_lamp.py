import tkinter as tk
import serial

# Connect to Arduino (adjust COM port as needed)
arduino = serial.Serial('/dev/ttyUSB0', 9600)

def send_motor():
    arduino.write(b'M')  # Send 'M' for motor

def send_lamp():
    arduino.write(b'L')  # Send 'L' for lamp

# GUI setup
root = tk.Tk()
root.title("Motor & Lamp Control")

btn_motor = tk.Button(root, text="Motor", command=send_motor, width=20, height=2)
btn_motor.pack(pady=10)

btn_lamp = tk.Button(root, text="Lamp", command=send_lamp, width=20, height=2)
btn_lamp.pack(pady=10)

root.mainloop()

