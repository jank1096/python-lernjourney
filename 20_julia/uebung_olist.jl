#!/usr/bin/env julia
#
# Praxis-Übung: Data Science mit Julia
# Aufgabenblatt vom 28.08.2026
# Datensatz: olist_customers_dataset.csv (Olist Brazilian E-Commerce, Kaggle)

using CSV, DataFrames, Plots


# =====================================================================
# Aufgabe 1: Daten laden & Inspektion
# =====================================================================

# 1. Pakete sind oben geladen (CSV, DataFrames, Plots)

# 2. CSV einlesen
df = CSV.read("olist_customers_dataset.csv", DataFrame)

# 3. Erste 5 Zeilen sowie Anzahl Zeilen und Spalten
println("--- Erste 5 Zeilen ---")
println(first(df, 5))

println("Zeilen:  ", nrow(df))
println("Spalten: ", ncol(df))


# =====================================================================
# Aufgabe 2: Aggregation & Analyse der Bundesstaaten
# =====================================================================

# 1. + 2. Nach Bundesstaat gruppieren und eindeutige Kunden zählen
kunden_pro_bundesstaat = combine(
    groupby(df, :customer_state),
    :customer_unique_id => (x -> length(unique(x))) => :anzahl_kunden
)

# 3. Absteigend sortieren und Top 10 herausfiltern
top10 = first(sort(kunden_pro_bundesstaat, :anzahl_kunden, rev = true), 10)

println("--- Top 10 Bundesstaaten ---")
println(top10)


# =====================================================================
# Aufgabe 3: Visualisierung mit Plots.jl
# =====================================================================

bar(top10.customer_state, top10.anzahl_kunden,
    title  = "Top 10 Bundesstaaten nach Kundenanzahl",
    xlabel = "Bundesstaat",
    ylabel = "Anzahl eindeutiger Kunden",
    color  = :teal,
    legend = false
)

savefig("top10_states.png")


# =====================================================================
# Aufgabe 4 (Zusatz): Detail-Analyse für São Paulo
# =====================================================================

# 1. Nur Zeilen aus dem Bundesstaat SP
df_sp = filter(row -> row.customer_state == "SP", df)

# 2. Top 5 Städte nach eindeutigen Kunden
kunden_pro_stadt = combine(
    groupby(df_sp, :customer_city),
    :customer_unique_id => (x -> length(unique(x))) => :anzahl_kunden
)

top5 = first(sort(kunden_pro_stadt, :anzahl_kunden, rev = true), 5)

println("--- Top 5 Städte in SP ---")
println(top5)

# 3. Zweites Balkendiagramm
bar(top5.customer_city, top5.anzahl_kunden,
    title    = "Top 5 Städte in São Paulo",
    xlabel   = "Stadt",
    ylabel   = "Anzahl eindeutiger Kunden",
    color    = :coral,
    legend   = false,
    xrotation = 20,             # sonst überlappen die längeren Städtenamen
    bottom_margin = 10Plots.mm  # Platz für die gedrehten Namen
)

savefig("top5_staedte_sp.png")
