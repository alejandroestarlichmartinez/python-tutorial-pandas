import pandas as pd

print("PANDAS")
print("")
"""
Pandas is a Python library used for working with data sets.

It has functions for analyzing, cleaning, exploring, and manipulating data.

The name "Pandas" has a reference to both "Panel Data", and "Python Data Analysis" and was created by Wes McKinney in 2008.
"""

mydataset = {
  'cars': ["BMW", "Volvo", "Ford"],
  'passings': [3, 7, 2]
}

myvar = pd.DataFrame(mydataset)
print(myvar)

# Series - A one-dimensional array holding data of any type
a = [1, 7, 2]

myvar = pd.Series(a)
print(myvar)
print(myvar[0]) # 1

myvar = pd.Series(a, index = ["x", "y", "z"]) # You can add labels to de serie
print(myvar)
print(myvar["y"]) # 7

# Key/Value objects as Series
calories = {"day1": 420, "day2": 380, "day3": 390}
myvar = pd.Series(calories)
print(myvar)
myvar = pd.Series(calories, index = ["day1", "day2"])
print(myvar)

# Dataframes ( multi-dimensional tables)
data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}
myvar = pd.DataFrame(data)
print(myvar)

print(myvar.loc[0]) # Use the loc attribute to return one or more specified row(s)
print(myvar.loc[[0, 1]]) # Get a list of indexes

# Read data files
df = pd.read_csv('data.csv')
print(df)
print(df.to_string()) # We use to_string to print de entire data
pd.options.display.max_rows = 5 # You can set the max rows to print
print(df)

df = pd.read_json('data.json') # You can also read json
print(df.to_string())

data = { # You can use a Python Dictionaries as JSON
  "Duration":{
    "0":60,
    "1":60,
    "2":60,
    "3":45,
    "4":45,
    "5":60
  },
  "Pulse":{
    "0":110,
    "1":117,
    "2":103,
    "3":109,
    "4":117,
    "5":102
  },
  "Maxpulse":{
    "0":130,
    "1":145,
    "2":135,
    "3":175,
    "4":148,
    "5":127
  },
  "Calories":{
    "0":409,
    "1":479,
    "2":340,
    "3":282,
    "4":406,
    "5":300
  }
}
df = pd.DataFrame(data)
print(df) 

# Data Analyzing
df = pd.read_csv('data.csv')
print(df.head(10).to_string()) # The head() method will return the top 5 rows.
print(df.tail()) # The tail() method will return the last 5 rows.
print(df.info()) # Gives you more information about the data set