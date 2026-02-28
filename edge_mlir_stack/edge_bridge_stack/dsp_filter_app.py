import csv

def run_dsp_pipeline(input_file="raw_robotic_telemetry.csv", output_file="clean_telemetry.csv"):
    """
    This is the 'Python App' a J&J developer writes. 
    In our final architecture, Polyphonic intercepts this and compiles it via MLIR.
    """
    print(f"📥 Loading noisy data from {input_file}...")
    
    # 1. Define a basic FIR (Finite Impulse Response) Low-Pass Filter
    # A simple moving average kernel that destroys high-frequency 50Hz noise
    filter_size = 15
    kernel = [1.0 / filter_size] * filter_size
    
    raw_data = []
    timestamps = []
    
    # Read the data
    with open(input_file, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            timestamps.append(row["timestamp_ms"])
            raw_data.append(float(row["raw_motor_torque_newtons"]))
            
    print(f"⚙️ Applying FIR Low-Pass Filter (Kernel Size: {filter_size})...")
    clean_data = []
    
    # 2. Apply the 1D Convolution (The math that DSP_MLIR will eventually accelerate)
    for i in range(len(raw_data)):
        if i < filter_size:
            clean_data.append(raw_data[i]) # Skip the edges
        else:
            # Multiply the data window by the filter kernel
            window = raw_data[i-filter_size : i]
            filtered_value = sum(val * k for val, k in zip(window, kernel))
            clean_data.append(filtered_value)

    # 3. Lingo-DB Event Trigger Simulation
    # Now that the noise is gone, we check for sudden tension spikes
    print("🔍 Scanning clean data for Surgical Events...")
    events_found = 0
    
    with open(output_file, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["timestamp_ms", "clean_motor_torque_newtons", "event_label"])
        
        for i in range(len(clean_data)):
            label = "NONE"
            # If the true force exceeds 10 Newtons, flag it!
            if clean_data[i] > 10.0:
                label = "HIGH_TENSION_EVENT"
                events_found += 1
                
            writer.writerow([timestamps[i], round(clean_data[i], 4), label])
            
    print(f"✅ Pipeline Complete! Wrote clean data to '{output_file}'.")
    if events_found > 0:
        print(f"🚨 CRITICAL: Detected 'HIGH_TENSION_EVENT' at {events_found} timestamps!")

if __name__ == "__main__":
    run_dsp_pipeline()
