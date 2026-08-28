using Plots

x = 1:10
y = x .^2
y2= x .^1.5

plot(x,y,  xlabel="x",ylabel="x²", title="Quadratische Funktion")

plot!(x,y2, label="x^1.5",lw=2,linestyle=:dash)

#savefig("plot1.png")