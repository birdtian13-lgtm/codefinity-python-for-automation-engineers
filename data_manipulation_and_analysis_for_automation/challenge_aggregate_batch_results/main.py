import pandas as pd

def summarize_batches(df):
    # Write your code here
    # .groupby() can group the data in a dataframe according to one column, obviously this can only be done is the data stored in this column is catorgerical/qualitative
    # with ["result"] now I selece the "result" column of each group
    # .agg() can not only make calculations with the aggregating functions, it can also return the results into columns with corresponding names
    # the new dataframe created after these operations are stored into a new dataframe variable: df_agg
    # using for examlle .mean() directly can do the same calculation, but without a proper column name, so I prefer to use .agg[]
    df_agg = df.groupby("batch_id")["result"].agg(["mean", "std"])
  
    # I change the column names to what the challenge required
    df_agg.columns = ["mean_result", "std_result"]

    # This is another way of changing column names, I think this is better when there are many more columns, and you only want to change some of them selectively
    # df_agg.rename(columns={"mean":"mean_result", "std":"std_result"}, inplace=True)
    
    return df_agg

# Create a dataframe variable on the basis of a dictionary
batch_data = pd.DataFrame({
    "batch_id": [1, 1, 1, 2, 2, 2, 3, 3],
    "result": [10.2, 10.5, 10.3, 9.8, 9.7, 9.9, 11.1, 11.3]
})

# Call the function, with the just created dataframe as the input 
summary_df = summarize_batches(batch_data)
print(summary_df)
