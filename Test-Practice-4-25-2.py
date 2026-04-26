import pandas as pd
import numpy as np

# READ ME: Practice on the Bottom, real questions produced by AI to calculate and provide a code solution are on the TOP.

# DATA FRAME
df = pd.read_excel('raw-data/Student Grades.xlsx')
print(df.head())

# **************QUESTIONS***********
# 1. Write a line of code to count how many rows have missing values in the 'Grade' column specifically.

print(df[df['Grade'].isna()])
print(df['Grade'].isna())




# 2 After dropping rows with any missing data, reset the index so it’s sequential again.

print(df)
df = df.dropna().reset_index(drop=True)
print(df)
# or
print(df.dropna().reset_index(drop=True))


# 3  Filter your DataFrame to keep only rows where the 'Grade' is greater than 90, and then display those rows.

print(df)
print(df[df['Grade'] > 90])







print(df.dtypes)
print(df['Student'])
print(df.isna())
print(df.info())
print(df['Year'].value_counts())
print(df['Year'].value_counts(dropna=False))
print(df.isna().sum())

print(df.isna().any(axis=1))
print(df['Class'].isna())

print((df['Grade'] > 90))
print(sum(df['Grade'] > 90))


print(sum(df['Class'].isna()),sum(df['Student'].isna()))
can call methods . after the var, but built func or func are before as var is inside
print(df['Year'].value_counts())

print(df['Grade'])
df['Grade'] = df['Grade'].fillna(df['Grade'].mean())
print(df['Grade'])


print(df['Class'].value_counts())
print(df.value_counts().isna())
print(df['Year'].value_counts(df['Senior']))

print(df['Year'].value_counts())

print(df.value_counts().isna())
print((df['Year'] == 'Senior').sum())
print(df['Year'].value_counts()['Senior'])
print(df)
print(df['Year'])
print(df[df.isna()])
print(df[df.isna().any(axis=1)])
print(df)

   FILLING IN MISSING DATA --- EDA
dfGradeMean = round(df['Grade'].mean(), 2) 
print(dfGradeMean)
df['Grade'] = df['Grade'].fillna(dfGradeMean)
print(df)
print(df)
print(df.dtypes)

updatedDfMissingData = df.fillna(
    {
        'Student': "No Name",
        'Class': "Not Assigned",
        'Year': " No Year",
        'Grade': "No Grade"
    }
)

print("hi")
print(updatedDfMissingData.dtypes)


df = pd.read_excel('raw-data/Alarm Survey Data.xlsx')


print(df)
print(df[df.isna().any(axis=1)])

df['sleep_quality'] = df['sleep_quality'].fillna("bad Sleep")

print(df['sleep_quality'].head(20))


print(df.head(10), df)


print(df[df['sleep_quality'].isna()])

df['sleep_quality'] = df['sleep_quality'].fillna("No FeedBack")
pd.set_option('display.max_rows', 500)
print(df['sleep_quality'])
print(df['sleep_quality'].isna())
print(df['sleep_quality'].isna())

print(df['sleep_quality'].isna())

print(df['sleep_quality'].value_counts(dropna=False))

df['sleep_quality'] = df['sleep_quality'].fillna(2)
print(df['sleep_quality'].value_counts(dropna=False))

df = pd.read_excel('raw-data/Student Grades.xlsx')
print(df)
# print(df['Class'].value_counts(dropna=False))

df['Class'] = df['Class'].fillna("not assigned")

print(df['Class'].value_counts(dropna=False))

print(df[df['Class'].isin(['Exploratory Data Analysis', 'EDA '])])


pd.set_option('display.max_rows', None)
print(df[df['Class'].isin(['Exploratory Data Analysis', 'EDA'])])




