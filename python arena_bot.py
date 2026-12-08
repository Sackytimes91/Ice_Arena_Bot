
import time
import subprocess
import platform
from datetime import datetime

# Temperature safety limits
SAFE_MIN = -7
SAFE_MAX = -4

# Network device IP address
DEVICE_IP = "127.0.0.1"

# Temperature file
TEMP_FILE = "temperatures.txt"

def ping_device(ip):
    """Check if the network device is online."""

    param = "-n" if platform.system().lower() == "windows" else "-c"

    try:
        result = subprocess.run(
            ["ping", param, "1", ip],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=5
        )

        return result.returncode == 0

    except subprocess.TimeoutExpired:
        return False


def check_temperature(temp):
    if temp < SAFE_MIN:
        return "TOO COLD"
    elif temp > SAFE_MAX:
        return "TOO WARM"
    else:
        return "NORMAL"


print("ICE ARENA TEMPERATURE MONITOR")
print("=" * 40)

while True:
    try:
        # Check network connection
        online = ping_device(DEVICE_IP)

        if online:
            print(f"Network Device {DEVICE_IP}: ONLINE")

            # Read temperature from text file
            with open(TEMP_FILE, "r") as file:
                temp = float(file.readline().strip())

            # Check temperature
            status = check_temperature(temp)

            print(f"Current Ice Temperature: {temp}°C")
            print(f"Status: {status}")

            # Log temperature
            log_entry = (
                f"{datetime.now()} | "
                f"{DEVICE_IP} | "
                f"{temp}°C | {status}\n"
            )

            with open("ice_log.txt", "a") as log:
                log.write(log_entry)

            if status != "NORMAL":
                print("ALERT: Ice temperature requires attention!")

        else:
            print(f"WARNING: Device {DEVICE_IP} is OFFLINE")

            with open("ice_log.txt", "a") as log:
                log.write(
                    f"{datetime.now()} | "
                    f"{DEVICE_IP} | DEVICE OFFLINE\n"
                )

        print("-" * 40)

        time.sleep(10)

    except FileNotFoundError:
        print(f"ERROR: {TEMP_FILE} was not found.")
        time.sleep(10)

    except ValueError:
        print("ERROR: Temperature file contains invalid data.")
        time.sleep(10)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
        break

    except Exception as e:
        print("Error:", e)
        time.sleep(10)

