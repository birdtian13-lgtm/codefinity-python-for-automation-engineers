def calibrate_and_filter_readings(sensor_readings, calibration_factor, threshold):
    # First, calibrate all readings
    calibrate_readings = [r * calibration_factor + 2 for r in sensor_readings]
    
    # Then filter out anything below the threshold with a "for" loop
    # "For" needs to colon to be executed
    # Colons are needed with all compound statement (if, for, while, def, class, try/except)
    filter_readings = []
    for r in calibrate_readings:
        if r >= threshold:
            filter_readings.append(r)
    return filter_readings

sensor_readings = [9.3, 15.8, 7.4, 12.1, 18.6, 5.2]
calibration_factor = 1.05
threshold = 13.0

filtered_readings = calibrate_and_filter_readings(sensor_readings, calibration_factor, threshold)
print(filtered_readings)
