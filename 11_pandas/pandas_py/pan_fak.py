import pandas as pd
from faker import Faker
import random

fake = Faker('de_DE')

data = []

for i in range(1,1001):
    data.append({
        "ID": i,
        'Name': fake.name(),
        "E-mail": fake.email(),
        "City": fake.city(),
        "Salary": round(random.uniform(30000,95000),2)
    })

df = pd.DataFrame(data)

df.to_csv("fake_data.csv", index=False)

print(df.head())

print(df.tail())

print(df.info())

print(df.shape)

print(df.columns)

print(df.max())
print(df.min())
print(df.describe())