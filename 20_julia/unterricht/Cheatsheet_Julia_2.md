**1. Daten laden & speichern (CSV.jl)**
Bevor du mit DataFrames arbeitest, musst du meistens Daten einlesen.
Dafür nutzt man das Paket CSV.jl.
>Befehl                                  Beschreibung
using CSV, DataFrames                   Lädt die nötigen Pakete.
df = CSV.read("daten.csv", DataFrame)   Liest eine CSV-Datei in einen DataFrame ein.
CSV.write("neu.csv", df)                Speichert einen DataFrame als CSV-Datei.


**2. Datenmanipulation (DataFrames.jl)**
DataFrames in Julia sind schnell und sehr flexibel.
Oft wird das Makro-Paket DataFramesMeta.jl dazu verwendet, da es die Syntax ähnlich wie dplyr in R macht, aber hier konzentrieren wir uns auf das Standard-Paket.

Erkunden des DataFrames
>Befehl                  Beschreibung
first(df, 5)            Zeigt die ersten 5 Zeilen an.
last(df, 3)             Zeigt die letzten 3 Zeilen an.
describe(df)            Gibt eine statistische Zusammenfassung aller Spalten.
names(df)               Gibt die Spaltennamen als Strings zurück.
nrow(df) / ncol(df)     Gibt die Anzahl der Zeilen / Spalten zurück.

Spalten auswählen und verändern
>Befehl                               Beschreibung
df.Alter oder df[!, :Alter]          Wählt die Spalte "Alter" aus (als Vektor).
df[:, [:Name, :Alter]]               Wählt mehrere Spalten aus (erstellt eine Kopie).
df.Gehalt = df.Gehalt .* 1.1         Erhöht alle Werte in der Spalte "Gehalt" um 10%.
rename!(df, :Alter => :Alter_Jahre)  Benennt die Spalte "Alter" um.

Filtern und Sortieren
>Befehl                             Beschreibung
filter(row -> row.Alter > 30, df)  Behält nur Zeilen, in denen das Alter über 30 ist.
subset(df, :Alter => x -> x .> 30) Eine schnellere, moderne Alternative zum Filtern.
sort(df, :Gehalt, rev=true)        Sortiert den DataFrame nach Gehalt (absteigend).
dropmissing(df)                    Entfernt alle Zeilen, die fehlende Werte (missing) enthalten.

Gruppieren und Aggregieren (Split-Apply-Combine)
# Gruppiert den DataFrame nach der Spalte "Abteilung"
gd = groupby(df, :Abteilung)
# Berechnet das durchschnittliche Gehalt pro Abteilung
combine(gd, :Gehalt => mean => :Durchschnittsgehalt)


**3. Visualisierung (Plots.jl)**
Plots.jl ist ein "Frontend", das bedeutet, du kannst verschiedene "Backends" (wie GR, Plotly, PyPlot) im Hintergrund nutzen, ohne deinen Code ändern zu müssen.

>Das Standard-Backend ist GR (sehr schnell).
>Die Grundfunktionen
>Die Syntax ist meistens: plot(x, y, argumente...).
>Für Streudiagramme nutzt man scatter, für Balken bar.
>Das !-Zeichen (z.B. plot!()) fügt einer bestehenden Grafik etwas hinzu, anstatt eine neue zu erstellen.

>Befehl                      Beschreibung
plot(x, y)                  Erstellt ein einfaches Liniendiagramm.
scatter(x, y)               Erstellt ein Streudiagramm (Punkte).
bar(Kategorien, Werte)      Erstellt ein Balkendiagramm.
histogram(daten, bins=10)   Erstellt ein Histogramm mit 10 "Körben".
plot!(x, y2)                Fügt der aktuellen Grafik eine weitere Linie hinzu.
savefig("plot.png")         Speichert das aktuelle Diagramm.

Wichtige Argumente für schöne Plots
Du kannst diese Argumente in fast jede Plot-Funktion werfen:

title="Mein Diagramm": Diagrammtitel.
xlabel="Zeit", ylabel="Wert": Achsenbeschriftungen.
label="Daten A": Name für die Legende (setze label=false, um sie auszublenden).
color=:red, lw=2 (Linienbreite), marker=:circle.

Beispiel: Daten visualisierenJuliausing Plots

x = 1:10
y1 = rand(10) # 10 zufällige Zahlen
y2 = x .* 2
# Erstes Diagramm erstellen
plot(x, y1, label="Zufall", title="Meine Analyse", xlabel="Index", lw=2)
# Zweite Linie hinzufügen (beachte das !)
plot!(x, y2, label="Trend", color=:red, linestyle=:dash)


**4. Weitere wichtige Data Science Pakete**
>Statistics:
Ein Standardpaket in Julia (muss mit using Statistics geladen werden) für Dinge wie mean(), median(), std().

>DataFramesMeta.jl:
Erlaubt Makros wie @subset(df, :Alter .> 30) oder @transform, was den Code oft lesbarer macht.

>StatsPlots.jl:
Eine Erweiterung für Plots.jl, die perfekt mit DataFrames harmoniert.
Erlaubt Syntax wie @df df scatter(:Alter, :Gehalt, group=:Abteilung) – generiert sofort einen nach Abteilungen farbcodierten Scatterplot direkt aus dem DataFrame.