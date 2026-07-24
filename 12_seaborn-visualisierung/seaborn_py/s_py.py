import seaborn as sns

print(sns.get_dataset_names())

df = sns.load_dataset("titanic")

df_n = df.dropna()
print(df.head())

print(df.info())

print(df.isnull().sum())

print(df_n.info())
