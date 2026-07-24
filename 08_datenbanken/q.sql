-- SQLite

-- SELECT
--     Kunden.Name,
--     Bestellungen.Menge
-- FROM Kunden
-- INNER JOIN Bestellungen
-- ON Kunden.KundenID = Bestellungen.KundenID

-- SELECT
--     Kunden.Name,
--     Produkte.Produkt,
--     Produkte.Preis,
--     Bestellungen.Menge
-- FROM Bestellungen
-- INNER JOIN Kunden
-- ON Kunden.KundenID = Bestellungen.KundenID
-- INNER JOIN Produkte
-- ON Produkte.ProduktID = Bestellungen.ProduktID


-- SELECT
--     Kunden.Name,
--     Bestellungen.BestellungID
-- FROM Kunden
-- LEFT JOIN Bestellungen
-- ON Kunden.KundenID = Bestellungen.KundenID


-- SELECT * FROM Kunden CROSS JOIN Produkte

-- Aufgabe:
-- 1.    Zeige:
--         * Kunden_name
--         * Produkt
--         * Preis

-- 2. Alle kunden Zeigen, auch ohne Bestellung.

-- 3. Umsatz berechnen jeder Bestellung. u = Preis * Menge


-- SELECT * FROM Kunden

-- INSERT INTO Kunden (Name,Stadt) VALUES ("anonym","Köln);

-- SELECT
--     Stadt,
--     COUNT(*) As Anzahl
-- FROM Kunden
-- GROUP BY Stadt

-- INSERT INTO Kunden (Name,Stadt) VALUES("anonym","Köln")

-- SELECT
--     ProduktID,
--     AVG(Menge)
-- From Bestellungen
-- GROUP BY ProduktID


-- SELECT
--     Kunden.Name,
--     SUM(Produkte.Preis * Bestellungen.Menge) AS Umsatz
-- FROM Bestellungen
-- JOIN Kunden
-- ON Kunden.KundenID = Bestellungen.KundenID
-- JOIN Produkte
-- ON Produkte.ProduktID = Bestellungen.ProduktID
-- GROUP BY Kunden.Name


-- Aufgabe:
--     * Wie viele Bestellungen hat jeder Kunde?
--     * Wie oft wurde jedes Produkt verkauft?
--     * Welcher Kunde hat den höchstens Umsatz?


-- SELECT
--     Stadt,
--     COUNT(*) AS Anzahl
-- FROM Kunden
-- GROUP BY Stadt
-- HAVING COUNT(*)>1


-- SELECT
--     Kunden.Name,
--     SUM(Produkte.Preis * Bestellungen.Menge) AS Umsatz
-- FROM Bestellungen
-- JOIN Kunden
-- ON Kunden.KundenID = Bestellungen.KundenID
-- JOIN Produkte
-- ON Produkte.ProduktID = Bestellungen.ProduktID
-- GROUP BY Kunden.Name
-- HAVING Umsatz > 500

-- Aufgabe:
--     * Zeige Städte mit mindestens zwei Kunden.
--     * Zeige Produkte die mehr als 2 mal verkauft wurden.
--     * Zeige kunden mit Umsatz über 1000€


-- SELECT AVG(Preis) FROM Produkte

-- SELECT * FROM Produkte
-- WHERE Preis > (SELECT AVG(Preis) FROM Produkte)


-- SELECT * FROM Produkte
-- WHERE Preis = (SELECT MAX(Preis) FROM Produkte)


-- SELECT * FROM Kunden WHERE KundenID IN (SELECT KundenID FROM Bestellungen)


-- SELECT * FROM Kunden WHERE KundenID NOT IN (SELECT KundenID FROM Bestellungen)


-- Aufgaben:
--     * Finde alle Produkte, deren Preis über dem Durchschnitt liegt.
--     * Finde den Kinden mit dem höchten Umsatz



SELECT
    Kunden.Name,
    SUM(Produkte.Preis * Bestellungen.Menge) AS Gesamtumsatz,
    COUNT(Bestellungen.BestellungID) AS AnzahlBestellungen
FROM Bestellungen
JOIN Kunden
ON Kunden.KundenID = Bestellungen.KundenID
JOIN Produkte
ON Produkte.ProduktID = Bestellungen.ProduktID
GROUP BY Kunden.Name
HAVING SUM(Produkte.Preis * Bestellungen.Menge) > 100
ORDER BY GESAmtumsatz DESC
