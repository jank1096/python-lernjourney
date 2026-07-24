Ω = {1,2,3,4,5,6} # Ω Omega

# Gerade Zahl / Teilmenge des Ergebnismenge
A = {2,4,6}

# Zahl größer als 4  / Teilmenge des Ergebnismenge
B = {5,6}

S.35 Wahrscheinlichkeitsverteilung - Bernoulli Verteilung - Binomial Verteilung 
# Mengenoperationen
# 1. Vereinigung  A∪B   / Bedeutet A oder B tritt ein
# 2. Schnitt A∩B        / Bedeutet A und B tritt ein
# 3. Differenz  A\B     / Bedeutet A tritt ein, B nicht
# 4. Komplement Aᶜ     / A tritt nicht ein

A∪B = {2,4,5,6}
A∩B = {6}
A\B = {2,4}

Aᶜ = Ω \ A = {1,3,5}
P(A) = 3/6 = 1/2
P(Aᶜ) = 1-P(A)= 1-(1/2) = 1/2

# Bayes Theorem
P(A):  Wahrscheinlichkeit, krank zu sein = 1%
P(B|A): Test ist positiv, wenn man krank ist = 99%
P(B|Aᶜ): Test ist positiv, obwohl man gesund ist = 5%

# GWahr. für positives Testergebnis
P(B) = P(B|A) P(A) + P(B|Aᶜ) P(Aᶜ)

P(B) = 0.99 * 0.01 + 0.05 * 0.99 = 0.0594

# Gesuchte Wahrscheinlichkeit (krank bei positivem Test):
P(A|B) = 0.99*0.01 / 0.0594 = 0.167

# Trotz positivem Test beträgt die Wahrscheinlichkeit, 
# tatsächlich krank zu sein, nur etwa 16,7%

# Vierfeldertafel
A: Person ist krank
Aᶜ: Person ist gesund
B: Test ist positiv
Bᶜ: Test ist negativ

# Gegeben:
P(A) = 0.01
P(B|A) = 0.99
P(B|Aᶜ) = 0.05

# Berechnung der Felder
P(A∩B)=0.01 * 0.99 = 0.0099
P(A∩Bᶜ)= 0.01 - 0.0099 = 0.0001
P(Aᶜ∩B)= 0.05*0.99 = 0.0495
P(Aᶜ∩Bᶜ)= 0.99 - 0.0495 = 0.9405

# bedingter Wahrscheinlichkeiten
P(A|B) = P(A∩B)/P(B) = 0.0099 / 0.0594 = 0.167

# Absolute Häufigkeit
n(A)
H(A)

# 25 Schülern und Schülerinnen
# 10 Tragen eine Brille
# 15 Tragen keine Brille

H(Brille) = 10
H(keine Brille) = 15

h(A) = n(A)/n
h(Brille) = 10/25 = 0.4


# Normalverteilung
## 68-95-99,7 Regel
P(μ-σ <= X <= μ+σ) =~ 68%
P(μ-2σ <= X <= μ+2σ) =~ 95%
P(μ-3σ <= X <= μ+3σ) =~ 99,7%

## Standartnormalverteilung
μ=0, σ=1
Z = X-μ / σ

##* Beispiel Die Körpergröße
μ= 170cm, σ=10cm

##* Gesucht: Wahrscheinlichkeit, dass eine Person 
##* zwischen 160 cm und 180 cm groß ist.
Z1 = 160 -170 / 10 = -1
Z2 = 180 -170 / 10 = 1

P(160 <= X <= 180) =~ 68%

