**1. Grundlagen & Variablen**
Julia erkennt Datentypen automatisch, man kann sie aber auch explizit angeben

>Befehl                  Beschreibung
x = 10                  Weist der Variablen x den Wert 10 zu.
x::Int64 = 10           Weist x zu und erzwingt den Typ Int64.
typeof(x)               Gibt den Datentyp von x zurück.
const y = 3.14          Deklariert eine Konstante (Typ sollte sich nicht ändern).
#Kommentar              Einzeiliger Kommentar.
#= ... =#               Mehrzeiliger Kommentar.


**2. Strings (Zeichenketten)**

>Befehl                  Beschreibung
s = "Hallo"             Erstellt einen String (immer doppelte Anführungszeichen).
c = 'A'                 Erstellt ein einzelnes Zeichen (Char, einfache Anführungszeichen).
s1 * s2                 Verbindet (konkateniert) zwei Strings (NICHT + wie in Python!).
"$s Welt"               String-Interpolation (Variablen mit $ einfügen).
length(s)               Gibt die Anzahl der Zeichen im String zurück.


**3. Datenstrukturen**
Arrays (Vektoren und Matrizen)
Arrays sind veränderbar (mutable) und sehr leistungsstark in Julia.

>Befehl                  Beschreibung
a = [1, 2, 3]           Erstellt einen 1D-Array (Vektor).
m = [1 2; 3 4]          Erstellt eine 2x2 Matrix (Leerzeichen für Spalten, ; für Zeilen).
a[1]                    Greift auf das erste Element zu (1-basierter Index).
a[end]                  Greift auf das letzte Element zu.
push!(a, 4)             Fügt die 4 am Ende des Arrays an (das ! zeigt, dass a verändert wird).
pop!(a)                 Entfernt und gibt das letzte Element zurück.
zeros(3, 3)             Erstellt eine 3x3 Matrix voller Nullen.


**Tuples & Dictionaries**

>Befehl                   Beschreibung
t = (1, "a", 3.5)        Erstellt ein Tuple (unveränderlich/immutable).
d = Dict("A"=>1, "B"=>2) Erstellt ein Dictionary (Schlüssel-Wert-Paare).
d["A"]                   Greift auf den Wert mit dem Schlüssel "A" zu (gibt 1 zurück).
haskey(d, "A")           Prüft, ob der Schlüssel im Dictionary existiert (gibt true zurück).


**4. Kontrollstrukturen**
>If-Else (Bedingungen)
x = 10
if x > 10
    println("Größer")
elseif x == 10
    println("Gleich")
else
    println("Kleiner")
end

>Schleifen (Loops)
# For-Schleife (von 1 bis 5)
for i in 1:5
    println(i)
end
# Iteration über ein Array
Tiere = ["Hund", "Katze", "Maus"]
for tier in Tiere
    println(tier)
end
# While-Schleife
n = 0
while n < 5
    n += 1
end


**5. Funktionen & Broadcasting**
Julia glänzt bei mathematischen und iterativen Funktionen.
Das Konzept des Multiple Dispatch erlaubt es, dieselbe Funktion für verschiedene Datentypen unterschiedlich zu definieren.

>Befehl                  Beschreibung
function f(x) ... end   Standard-Weg, eine Funktion zu definieren.
f(x) = x^2 + 2x - 1     Einzeilige (mathematische) Funktionsdefinition.
x -> x^2                Anonyme Funktion (Lambda-Funktion).
f.(a)                   Broadcasting! f auf jedes Element im Array a (Punkt . ist wichtig).

>Beispiel für Broadcasting:
a = [1, 2, 3]
# Quadriert jedes Element im Array (gibt [1, 4, 9] zurück)
b = a .^ 2


**6. Eigene Typen (Structs)**
In Julia gibt es keine "Klassen" im klassischen objektorientierten Sinn, sondern structs und Funktionen, die darauf operieren.

# Unveränderlich (Standard)
struct Punkt
    x::Float64
    y::Float64
end
p1 = Punkt(1.0, 2.0)
# Veränderlich (Mutable)
mutable struct Spieler
    name::String
    level::Int
end
s1 = Spieler("Arthur", 1)
s1.level = 2 # Erlaubt, da "mutable"


**7. Paketverwaltung (Pkg)**
Julia hat einen eingebauten Paketmanager.
Wenn du im Terminal in der Julia-REPL (der Kommandozeile) bist, drücke ], um in den Pkg-Modus zu wechseln.

>REPL-Befehl (nach ])            Beschreibung
add DataFrames                  Installiert das Paket "DataFrames".
rm DataFrames                   Entfernt das Paket.
update                          Aktualisiert alle Pakete.
status                          Zeigt alle installierten Pakete an.

>Im Code selbst lädst du Pakete so:
using DataFrames # Lädt das Paket für die Nutzung


**8. Nützliche Makros & Helfer**
Makros in Julia beginnen immer mit einem @.

>Befehl                  Beschreibung
@time f(x)               Führt f(x) aus und misst exakt die benötigte Zeit und Speicherzuweisung.@show x                  Druckt den Namen der Variable und ihren Wert (z.B. x = 10).
? in der REPL            Öffnet den Hilfe-Modus z.B. println , um die Doku zu sehen.