import pandas as pd

def clean_and_transform_device_data(df, min_value, max_value):
    # Write your code here
    # This line filters df to keep only rows where reading is reading value
    # is less than min_value or greater than max_value
    # I used .copy() at the end of the line to create a copy of the original df dataframe, to avoid possible confusion
    df = df[(df["reading"] >= min_value) & (df["reading"] <= max_value)].copy()

    # This line uses .loc to tell panda where I exactly want to alter in this dataframe
    # This method uses less memory, increasing speed, but may cause confusion. I didn't use it here.
    # df.loc[:, "reading_fahrenheit"] = df["reading"] * 9/5 + 32

    # This line creates a new column with the index of "reading_fahrenheit"
    df["reading_fahrenheit"] = df["reading"] * 9/5 + 32
    return df

# Create a panda dataframe based on a dictionary 
device_data = pd.DataFrame({
    'device_id': ['A01', 'A02', 'A03', 'A04', 'A05'],
    'reading': [22.5, 35.1, -10.2, 28.0, 48.7]
})

min_value = 0.0
max_value = 40.0

# Call the function, save the changed dataframe to a new dataframe called "result"
result = clean_and_transform_device_data(device_data, min_value, max_value)
print(result)
