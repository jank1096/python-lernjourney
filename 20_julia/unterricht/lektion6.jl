using Plots

# 1. Streudigramm
# x = randn(100)
# y = randn(100)

# scatter(x,y,
#     title="Steudigramm",
#     xlabel="Messwert X",
#     ylabel="Messwert Y",
#     color = :purple,
#     alpha= 0.6,
#     markersize=6,
#     label="Stichprobe"
# )


# 2. Histogramm

# data = randn(1000)

# histogram(data,
# bins=30,
# color= :skyblue,
# normalize= :pdf,
# label= "Histogramm",
# title="Datenverteilung"
# )

# density!(data, color= :darkblue, lw=3, label="Dichte")

# 3. Balkendiagramm
# kategorien = ["Grouppe A","Grouppe B","Grouppe C","Grouppe D"]
# werte = [23,45,12,38]

# bar(kategorien,werte,
#     title="Kategorie Vergleich",
#     color= :orange,
#     legend=false,
#     ylabel="Anzahl"
# )

# 4. 3D-Plot
# z = f(x,y)

# x = -3:0.1:3
# y = -3:0.1:3
# f(x,y)=sin(x) * cos(y)

# surface(x,y,f,
#     title="3D Plot",
#     colorbar = true,
#     camera = (40,30)
# )

# 5. Mehrere Teildiagramme

x = 1:50
y1 = randn(50)
y2 = cumsum(randn(50))

p1 = plot(x,y1, title="Rauschen", color=:red)
p2= plot(x,y2,title="Random Walk", color=:green)
p3= histogram(y1, title="Verteilung", color=:blue)
p4= scatter(y1,y2, title="Korrelation", color=:orange)

plot(p1,p2,p3,p4, layout=(2,2), legend=false)