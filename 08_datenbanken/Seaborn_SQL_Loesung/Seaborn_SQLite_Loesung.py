import os
import seaborn as sns
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, 'analytics_storage.db')
img_path = os.path.join(BASE_DIR, 'diamond_analysis.png')

print(f"Dateien werden im folgenden Verzeichnis gespeichert:\n{BASE_DIR}\n" + "-"*50)

# Aufgabe 1
df = sns.load_dataset('diamonds')
print("Erste Zeilen des Datensatzes 'diamonds':")
print(df.head())
print("\n" + "-"*50 + "\n")

# Aufgabe 2
df_analysis = df.groupby('cut', observed=False).agg(
    anzahl=('cut', 'count'),
    avg_carat=('carat', 'mean'),
    max_price=('price', 'max'),
    avg_price=('price', 'mean')
)

print("Aggregierter Analyse-DataFrame:")
print(df_analysis)

# Aufgabe 3
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='cut', y='price', palette='Set2')
plt.title('Preisverteilung der Diamanten nach Schliffqualität (Cut)')
plt.xlabel('Schliffqualität (Cut)')
plt.ylabel('Preis (Price)')
plt.tight_layout()
plt.savefig(img_path)
print(f"\nGrafik wurde erfolgreich gespeichert unter:\n{img_path}")

# Aufgabe 4
conn = sqlite3.connect(db_path)
df_analysis.to_sql('diamond_metrics', conn, if_exists='replace', index=True)
print(f"\nDaten wurden erfolgreich in der Datenbank gespeichert unter:\n{db_path}")
conn.close()