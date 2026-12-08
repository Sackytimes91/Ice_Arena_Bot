import time
from datetime import datetime

SAFE_MIN = -7
SAFE_MAX = -4

def check_temperature(temp):
    if temp < SAFE_MIN:
        return "TOO COLD"
    elif temp > SAFE_MAX:
        return "TOO WARM"
    else:
        return "NORMAL"

while True:
    try:
        with open("temperatures.txt", "r") as file:
            temp = float(file.readline().strip())

        status = check_temperature(temp)

        print(f"Current Ice Temperature: {temp}°C")
        print(f"Status: {status}")

        log_entry = f"{datetime.now()} | {temp}°C | {status}\n"

        with open("ice_log.txt", "a") as log:
            log.write(log_entry)

        if status != "NORMAL":
            print("ALERT: Ice temperature requires attention!")

        print("-" * 40)

        time.sleep(10)

    except Exception as e:
        print("Error:", e)
        break
