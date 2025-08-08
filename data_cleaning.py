import pandas as pd

print("DATA CLEANING")
print("")
"""
Data cleaning means fixing bad data in your data set.

Bad data could be:
  - Empty cells
  - Data in wrong format
  - Wrong data
  - Duplicates
"""

# Remove Rows - One way to deal with empty cells is to remove rows that contain empty cells.
df = pd.read_csv('data.csv')
new_df = df.dropna() # Return a new data frame woth no empty cells
print(new_df.to_string())

df.dropna(inplace = True) # CHange the original DataFrame
print(df.to_string())

df.fillna(130, inplace = True) # With the same system, you can replace empty values using fillna

df.fillna({"Calories": 130}, inplace=True) # Replace NULL values in the "Calories" columns with the number 130

# Mean, Median, or Mode
df = pd.read_csv('data.csv')
x = df["Calories"].mean() # Calculate the MEAN, and replace any empty values with it
df.fillna({"Calories": x})

x = df["Calories"].median() # Calculate the MEDIAN, and replace any empty values with it
df.fillna({"Calories": x})

x = df["Calories"].mode()[0]
df.fillna({"Calories": x}) # Calculate the MODE, and replace any empty values with it

# Convert Into a Correct Format
df = pd.read_csv('data.csv')
df['Date'] = pd.to_datetime(df['Date'], format='mixed')
print(df.to_string())

# Fixing wrong data
df.loc[7, 'Duration'] = 45 # Set "Duration" = 45 in row 7:

for x in df.index:
  if df.loc[x, "Duration"] > 120:
    df.loc[x, "Duration"] = 120

for x in df.index:
  if df.loc[x, "Duration"] > 120:
    df.drop(x, inplace = True) # You can remove specific rows

print(df.duplicated()) # Returns true for every row duplicated
df.drop_duplicates() # You can remove duplicates and use inplace = True to do it in the dataset, otherwise, a copy without duplicates will be created