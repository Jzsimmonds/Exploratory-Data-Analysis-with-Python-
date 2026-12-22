# Dealing  with missing values 
# Importing the libraries 
import pandas as pd 
# importing the dataset
marketing_data = pd.read_csv("G:\My Drive\Learning Exploratory Data Analysis\Preparing Data for EDA\data\marketing_campaign.csv")
# I subset the data to only include the relevant columns
marketing_data = marketing_data[["ID", "Year_Birth", "Education", "Income"]]
# I inspect the data to see the first few rows and check the number of columns and rows 
print(marketing_data.head())
# I want to check the shape 
print("shape:", marketing_data.shape)
# Now I want to check for missing values in the dataset
print("Missing values per column:")
print(marketing_data.isnull().sum())
# Now I want to drop the missing values, using the dropna() method
marketing_data_withoutna = marketing_data.dropna(how="any")
# I want to check the shape of the new dataset after dropping the missing values
print("shape after dropping missing values:", marketing_data_withoutna.shape)
