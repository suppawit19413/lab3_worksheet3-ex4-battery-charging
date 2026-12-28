battery_level = int(input("Enter battery level (%): "))
charger_status = int(input("Is the charger connected? (1 = Yes, 0 = No): "))
is_connected = bool(charger_status)

if battery_level < 20 and not is_connected:
    print("WARNING: CONNECT THE CHARGER")
elif battery_level == 100:
    print("BATTERY FULL")
elif battery_level >= 20 and battery_level <= 99 and is_connected:
    print("CHARGING")
else:
    print("BATTERY STATUS: NORMAL")
