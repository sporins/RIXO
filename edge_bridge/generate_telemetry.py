import csv, random
with open('raw_robotic_telemetry.csv', 'w') as f:
    writer = csv.writer(f)
    writer.writerow(['timestamp_ms', 'motor_torque_newtons'])
    for i in range(10000):
        torque = 15.0 if 4900 <= i <= 5100 else random.uniform(1.0, 3.0)
        writer.writerow([i, torque])
print("✅ Success! Generated 10000 lines of raw surgical data in 'raw_robotic_telemetry.csv'.")
