
import pandas as pd

s = pd.Series([1,2,3,4,5])
df = pd.read_excel('data.xlsx')



pd.read_csv('data.csv')
pd.DataFrame({'A': [1, 2], 'B': [3, 4]})

h = df.head(n=1)
print(h)

t = df.tail(n=2)
print(t)

s = df.shape
print(s)

print(df.columns)

print(df.info())

print(df.describe())




