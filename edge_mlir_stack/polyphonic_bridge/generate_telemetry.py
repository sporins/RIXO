import csv
import math
import random

def generate_surgical_data(filename="raw_robotic_telemetry.csv", duration_seconds=10, sample_rate_hz=1000):
    """
    Generates synthetic robotic telemetry mimicking a surgical robot.
    - Surgeon Movement (Signal): Low frequency (~1 Hz)
    - Motor Vibration (Noise): High frequency (~50 Hz) + random static
    - Surgical Event: A massive spike in tension at exactly 5 seconds
    """
    total_samples = duration_seconds * sample_rate_hz
    
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["timestamp_ms", "raw_motor_torque_newtons"])
        
        for i in range(total_samples):
            time_sec = i / sample_rate_hz
            timestamp_ms = int(time_sec * 1000)
            
            # 1. The "True" Signal (The slow, intentional movement of the surgeon pulling tissue)
            surgeon_movement = math.sin(2 * math.pi * 1.0 * time_sec) * 5.0  # 1 Hz wave, amplitude 5
            
            # 2. The "Noise" (The high-speed vibration of the robot's metal gears)
            motor_vibration = math.sin(2 * math.pi * 50.0 * time_sec) * 2.5 # 50 Hz wave, amplitude 2.5
            electrical_static = random.uniform(-0.5, 0.5)
            
            # 3. The "Event" (The surgeon suddenly hits a tough blood vessel at the 5-second mark)
            event_spike = 0
            if 4.9 < time_sec < 5.1:
                event_spike = 15.0 # Sudden massive jump in force
            
            # Combine them all into the raw hardware reading
            raw_torque = surgeon_movement + motor_vibration + electrical_static + event_spike
            
            # Write to our database file
            writer.writerow([timestamp_ms, round(raw_torque, 4)])

    print(f"✅ Success! Generated {total_samples} lines of raw surgical data in '{filename}'.")
    print("This file contains the high-frequency motor noise that DSP_MLIR will clean.")

if __name__ == "__main__":
    generate_surgical_data()
