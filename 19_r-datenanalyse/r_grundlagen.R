alter <- c(21, 25, 31, 42, 35)

mean(alter)
median(alter)
min(alter)
max(alter)


alter <- 25

if (alter >= 18) {
  print("Volljährig")
} else {
  print("Minderjährig")
}


for (i in 1:5) {
  print(i)
}


berechne_mittelwert <- function(x) {
  mean(x)
}

berechne_mittelwert(c(10, 20, 30))

kunden <- data.frame(
  Name = c("Anna", "Peter", "Ali", "Maria"),
  Alter = c(23, 35, 28, 41),
  Umsatz = c(1200, 2500, 1800, 3200)
)

print(kunden)


head(kunden)
str(kunden)
summary(kunden)
nrow(kunden)
ncol(kunden)

kunden$Alter
kunden$Umsatz

kunden[kunden$Umsatz > 2000, ]


daten <- data.frame(
  Alter = c(20, 25, NA, 40, 35),
  Umsatz = c(1000, 1500, 2000, NA, 3000)
)

is.na(daten)

na.omit(daten)

daten$Alter[is.na(daten$Alter)] <- mean(daten$Alter, na.rm = TRUE)

install.packages("tidyverse")
library(dplyr)

kunden %>%
  filter(Umsatz > 2000)

kunden %>%
  select(Name, Umsatz)

kunden %>%
  arrange(desc(Umsatz))

kunden %>%
  mutate (Umsatz_pro_Jahr = Umsatz * 12)


kunden %>%
  group_by(Alter) %>%
  summarise(
    Durchschnitt = mean(Umsatz)
  )


library(ggplot2)

ggplot(kunden, aes(x = Alter, y = Umsatz)) +
  geom_point()

ggplot(kunden, aes(x = Name, y = Umsatz)) +
  geom_col()


ggplot(kunden, aes(x = Umsatz)) +
  geom_histogram()


mean(kunden$Umsatz)
median(kunden$Umsatz)

daten <- read.csv("kunden.csv")

head(daten)


library(readr)

daten <- read_csv("kunden.csv")


write_csv(daten, "bereinigte_kunden.csv")

library(readxl)

daten <- read_excel("kunden.xlsx")


library(DBI)
library(RSQLite)

con <- dbConnect(
  SQLite(),
  "firma.db"
)

kunden <- dbGetQuery(
  con,
  "SELECT * FROM kunden"
)


kunden %>%
  group_by(Abteilung) %>%
  summarise(
    Umsatz = sum(Umsatz)
  )
