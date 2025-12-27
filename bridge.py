import serial
import requests
import time

# --- CONFIGURATION ---
SERIAL_PORT = "COM3"  # CHECK YOUR DEVICE MANAGER
BAUD_RATE = 115200
SERVER_URL = "http://127.0.0.1:5000/update"

def main():
    print(f"Connecting to Tiva on {SERIAL_PORT}...")
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        time.sleep(2) # Wait for connection to stabilize
        print("Connected!")
    except Exception as e:
        print(f"Error opening serial port: {e}")
        return

    while True:
        try:
            if ser.in_waiting > 0:
                # Read line from Tiva
                line = ser.readline().decode('utf-8', errors='ignore').strip()
                
                # specific check to ignore debug messages like "System Started"
                if not line or "System" in line:
                    continue

                print(f"Raw from Tiva: {line}")

                # Expecting CSV: "25.50,60.20,105"
                parts = line.split(',')
                if len(parts) == 3:
                    try:
                        payload = {
                            "temperature": float(parts[0]),
                            "humidity": float(parts[1]),
                            "gas": int(float(parts[2])) # Handle cases like 100.0
                        }
                        
                        # Send to Flask Server
                        requests.post(SERVER_URL, json=payload, timeout=1)
                        print(f"Sent to Server: {payload}")
                        
                    except ValueError:
                        print("Parsing Error: Data was not numbers")
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(1)

if __name__ == "__main__":
    main()