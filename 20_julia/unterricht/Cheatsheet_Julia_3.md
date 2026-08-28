**In Julia gibt es zwei große Ökosysteme für Machine Learning:**
Eines für klassisches Machine Learning (ähnlich wie scikit-learn in Python) und eines für Deep Learning (ähnlich wie PyTorch oder TensorFlow).
Da Julia mathematische Formeln fast 1:1 in Code übersetzen kann, ist es besonders im Deep-Learning-Bereich extrem beliebt.

>Hier sind die wichtigsten Pakete:

**MLJ.jl**
Das Standard-Framework für klassisches Machine Learning.
Es bündelt hunderte Algorithmen (Random Forests, SVMs, lineare Modelle) unter einer einheitlichen Syntax.
Äquivalent in Python -> scikit-learn

**Flux.jl**
Das Flaggschiff für Deep Learning / Neuronale Netze.
Es ist komplett in Julia geschrieben (im Gegensatz zu PyTorch, das C++ im Hintergrund nutzt), was es extrem flexibel und anpassbar macht.
Äquivalent in Python -> PyTorch / TensorFlow

**Turing.jl**
Spezialisiert auf probabilistisches (Bayesianisches) Machine Learning.
Es wird genutzt, wenn Unsicherheiten in Vorhersagen modelliert werden müssen.
Äquivalent in Python -> PyMC / Stan


**Beispiel 1: Klassisches Machine Learning mit MLJ.jl**
Hier trainieren wir einen einfachen Entscheidungsbaum (Decision Tree) auf dem bekannten Iris-Datensatz.
Das Konzept von MLJ basiert auf "Machines", die ein Modell mit Daten verknüpfen.
# Zuerst Pakete laden (müssen vorher mit ] add MLJ DecisionTree installiert werden)
using MLJ
# 1. Beispieldaten laden (Iris-Datensatz)
X, y = @load_iris
# 2. Modell auswählen und laden
DecisionTreeClassifier = @load DecisionTreeClassifier pkg=DecisionTree
modell = DecisionTreeClassifier(max_depth=3) # Maximale Baumtiefe setzen
# 3. Daten aufteilen (70% Training, 30% Test)
train_indices, test_indices = partition(eachindex(y), 0.7, shuffle=true)
# 4. Maschine (Modell + Daten) aufsetzen und trainieren
maschine = machine(modell, X, y)
fit!(maschine, rows=train_indices) # Das ! bedeutet, dass die Maschine verändert wird
# 5. Vorhersagen auf den Testdaten treffen
vorhersagen = predict_mode(maschine, rows=test_indices)
# 6. Genauigkeit (Accuracy) berechnen
genauigkeit = accuracy(vorhersagen, y[test_indices])
println("Die Genauigkeit liegt bei: ", round(genauigkeit * 100, digits=2), "%")


**Beispiel 2: Ein simples Neuronales Netz mit Flux.jl**
Flux zeichnet sich durch seine simple, fast schon mathematische Syntax aus.
Hier erstellen wir ein kleines neuronales Netz, das Muster in Daten erkennen könnte.

using Flux
# 1. Ein einfaches Modell (Chain reiht Schichten aneinander)
modell = Chain(
    Dense(10 => 32, relu), # Versteckte Schicht: 10 Eingänge, 32 Ausgänge, ReLU-Aktivierung
    Dense(32 => 2)         # Ausgabeschicht: 32 Eingänge, 2 Ausgänge (z.B. für 2 Klassen)
)
# 2. Dummy-Daten erzeugen (10 Merkmale, 1 Beispiel)
# In Flux nutzt man standardmäßig Float32 für bessere Performance
eingabedaten = rand(Float32, 10) 
# 3. Daten durch das Netz schicken (Forward Pass)
vorhersage = modell(eingabedaten)
println("Vorhersage-Werte: ", vorhersage)