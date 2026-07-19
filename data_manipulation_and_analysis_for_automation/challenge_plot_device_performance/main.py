import pandas as pd
import matplotlib.pyplot as plt
# import library pandas for data aggregation
# import library matplotlib for graph plotting

def plot_device_performance(df):
    # Write your code here
    # Accessing four columns from the dataframe df, store them in different lists, so they are ready for plotting
    time = df["Time"]
    deviceA = df["DeviceA"]
    deviceB = df["DeviceB"]
    deviceC = df["DeviceC"]

    # Plotting three lines using "time" as the same X data, colours and markers are specified
    # label="Device A" specifies a label for each line, which will later appear in legend
    plt.plot(time, deviceA, color="blue", marker="o", label="Device A")
    plt.plot(time, deviceB, color="green", marker="s", label="Device B")
    plt.plot(time, deviceC, color="red", marker="^", label="Device C")
    # Give the graph a title, and X and Y labels
    plt.title("Device Performance Comparison")
    plt.xlabel("Time")
    plt.ylabel("Performance Metric")
    # Define legend specify the position of legend box, there are only certain values are acceptable for "loc="
    # "bbox_to_anchor" needs to be used together with "loc", the two numbers if the relative shift of the legend box from it's basic origin defined by "loc"
    plt.legend(loc="lower left", bbox_to_anchor=(0, 0.2))
    # Show the graph
    plt.show()
    # This function doesn't need a return value, this is allowed in Python


data = {
    "Time": ["2024-06-01", "2024-06-02", "2024-06-03", "2024-06-04", "2024-06-05"],
    "DeviceA": [88, 90, 85, 87, 92],
    "DeviceB": [78, 80, 79, 82, 81],
    "DeviceC": [95, 94, 96, 97, 98]
}
df = pd.DataFrame(data)

plot_device_performance(df)
