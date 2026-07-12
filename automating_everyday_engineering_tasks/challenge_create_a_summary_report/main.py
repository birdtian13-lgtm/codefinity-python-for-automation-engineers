def create_summary_report(average, minimum, maximum):

    report_name = "Summary Report"
    
    report = (
        f"{report_name}\n"
        f"{'-'*30}\n"
        f"{'Average Value:':<18} {average:.2f}\n"
        f"{'Minimum Value:':<18} {minimum:.2f}\n"
        f"{'Maximum Value:':<18} {maximum:.2f}\n"
    )

    print(report)
    
    # For this particular challenge, this line is not required, however
    # in general, return a value at the end of a function is a good habit
    return report
# Sample data
avg = 23.456
min_val = 12.345
max_val = 34.567

# Assign the function return value to a variable "result", 
# so that the return value is not unnessarily printed out
result = create_summary_report(avg, min_val, max_val)

# print(result)