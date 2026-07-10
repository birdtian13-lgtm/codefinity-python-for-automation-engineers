def parse_log(log_data):

    # Write your code here
    
    # Split the log data into individual lines after removing trailing while spaces
    log_lines = log_data.strip().split('\n')
    
    # Create a dictionary variable to store counts of each type of messages
    # The text strings are keys, and the number of counts are values
    log_levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}

    # This is a nested for loop, first loop through the list log_lines 
    # Then through the dictionary log_levels, counts are stored to the values of log_levels 
    for line in log_lines:
        for level in log_levels:
            if level in line:
                log_levels[level] += 1

    # The three values from log_levels are stored as three integer variables
    error_count = log_levels["ERROR"]
    warning_count = log_levels["WARNING"]
    info_count = log_levels["INFO"]
    
    
    
    # Print all ERROR messages, start from creating a list error_lines   
    error_lines = []

    # Loop through log_lines, if one line is ERROR, then add it 
    # as an item to the list error_lines with "append"
    for line in log_lines:
        if "ERROR" in line:
            error_lines.append(line)

    # Print all lines in error_lines with a for loop
    for error in error_lines:
        print(error)

    # Create a tuple variable "Counts", then store the counts and error_lines in iter
    # Tuple is not changable
    Counts = (error_count, warning_count, info_count, error_lines)

    # Create a string "summary", for a human-readable text 
    summary = ""
    print(summary)

    # Return value at the end of a function, otherwise there is no return
    return Counts


# A multiline string was created with triple quotation marks
# This block is out of the function body, there it has zero indentation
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

# Call the function, so of course it is also out of the function body and has no indentation
result = parse_log(log_data)
