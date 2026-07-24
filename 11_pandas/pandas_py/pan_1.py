import pandas as pd    # Panel Data- Python Data Analysis


#df = pd.read_csv("detei.csv")

daten = {
    "ID": [1,2,3,4],
    "Name": ["Ali","anonym","Jan","anonym"],
    "Age": [34,33,28,29],
    "City": ["Tunis","Köln","Düsseldorf","Bergischgladbach"]
}


df = pd.DataFrame(daten)

print(df)

df.to_csv("kunden.csv", index=False) # , sep=";"

#df_new = pd.read_csv("kunden_new.csv")
df_new = pd.read_excel("kunden_new.xlsx")

print(df_new)