import pandas as pd 

df = pd.read_excel('raw-data/Student Grades.xlsx')
# print(df)

# print(df[df.isna().any(axis=True)])

# print(df[df.isna().any(axis=True)].dropna())

# print(df[df.isna().any(axis=1)].dropna(subset = ['Grade' ,'Class']))

# print(df)
 
# df.dropna(subset=['Grade', 'Class'], inplace=True)

# print(df)

# IMPUTING DATA 
#fillna()




# import pandas as pd

# df = pd.read_excel('raw-data/Student Grades.xlsx')

# print("Original Data:")
# print(df)

# # Fill NaN in Grade with the mean
# df['Grade'] = df['Grade'].fillna(df['Grade'].mean())

# # Fill NaN in Class with a placeholder (example)
# df['Class'] = df['Class'].fillna('Unknown')

# # Fill NaN in Student with a placeholder (optional)
# df['Student'] = df['Student'].fillna('Unknown')

# # Fill NaN in Year with a placeholder (optional)
# df['Year'] = df['Year'].fillna('Unknown')

# print("\nUpdated Data (NaNs filled):")
# print(df)
df['Class'].fillna(['Class'])
print(df)