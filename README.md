# Ice Arena Temperature Monitoring Bot

## Challenge

Arena operators need to maintain proper ice conditions for player safety and performance. Maintaining consistent ice temperatures is important for ensuring safe playing conditions and preventing problems with the ice surface.

## What It Does

This Python bot monitors ice temperature using a text file and checks whether a designated device on the local network is online.

The program checks the network connection using ping, reads the current temperature from `temperatures.txt`, and alerts staff when temperatures move outside the acceptable range.

## Features

- **Network Monitoring:** Pings a designated network device to check whether it is online.
- **Temperature Monitoring:** Reads ice temperature from `temperatures.txt`.
- **Temperature Alerts:** Identifies temperatures that are too cold or too warm.
- **Temperature Logging:** Records temperature readings, timestamps, network IP addresses, and status information in `ice_log.txt`.
- **Status Display:** Displays network connectivity and current ice temperature in the terminal.
- **Automatic Monitoring:** Repeats monitoring every 10 seconds.
- **Error Handling:** Detects missing temperature files and invalid temperature readings.

## Temperature Limits

The bot uses the following acceptable ice temperature range:

| Status | Temperature |
|---|---|
| Too Cold | Below -7°C |
| Normal | -7°C to -4°C |
| Too Warm | Above -4°C |

## Project Files

- `arena_bot.py` – Main Python monitoring program.
- `temperatures.txt` – Contains the current ice temperature reading.
- `ice_log.txt` –
