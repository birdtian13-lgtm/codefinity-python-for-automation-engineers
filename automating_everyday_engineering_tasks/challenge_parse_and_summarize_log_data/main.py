def parse_log(log_data):

    # Write your code here
    
    # Split the log data into individual lines
    log_lines = log_data.strip().split('\n')
    
    # Create a dictionary to store counts of each type of messages
    log_levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    
    for line in log_lines:
        for level in log_levels:
            if level in line:
                log_levels[level] += 1
                
    error_count = log_levels["ERROR"]
    warning_count = log_levels["WARNING"]
    info_count = log_levels["INFO"]
    
    
    
    # Print all ERROR messages   
    error_lines = []
    
    for line in log_lines:
        if "ERROR" in line:
            error_lines.append(line)
    
    for error in error_lines:
        print(error)
    
    Counts = (error_count, warning_count, info_count, error_lines)
    
    summary = ""
    print(summary)
            
    return Counts



log_data = """
2024-07-01 10:00:01 INFO System started successfully
2024-07-01 10:01:15 WARNING Disk usage at 85%
2024-07-01 10:02:22 ERROR Failed to connect to database
2024-07-01 10:03:30 INFO User logged in: admin
2024-07-01 10:04:05 ERROR Timeout while waiting for response
2024-07-01 10:05:10 WARNING High memory usage detected
2024-07-01 10:06:12 INFO Scheduled backup completed
2024-07-01 10:07:19 ERROR Unable to write to log file
"""

result = parse_log(log_data)
