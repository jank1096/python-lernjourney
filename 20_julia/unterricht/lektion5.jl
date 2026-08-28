#!/usr/bin/env julia

print("Please enter a number 1: ")
num1 = readline()
print("Please enter a number 2: ")
num2 = readline()

println("Number 1: ",num1)
println("Number 2: ",num2)

zahl1 = tryparse(Float64,num1)
zahl2 = tryparse(Float64,num2)

if zahl1 !== nothing && zahl2 !==nothing
    println("Summe der beide Zahlen:", zahl1+zahl2)
else
    println("Etwas schief gelaufen : ", num1, "  ", num2)
end
