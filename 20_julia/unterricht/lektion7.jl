using CairoMakie

# 1. Streudiagramm

# x = randn(200)
# y = randn(200)
# z=sqrt.(x.^2 .+ y.^2)

# fig= Figure(size=(600,450))
# ax = Axis(fig[1,1], title="Scatter Plot", xlabel="X",ylabel="y")


# sc = Makie.scatter!(ax, x,y, color=z, colormap=:viridis, markersize=10)
# Colorbar(fig[1,2],sc,label="Abstand")

# fig

# 2. 3D Plot

x = range(-3,3,length=100)
y = range(-3,3,length=100)

z = [sin(x_val)*cos(y_val) for x_val in x,y_val in y]

fig = Figure(size=(700,450))
ax = Axis3(fig[1,1], title="3D Plot", azimuth=0.8, elevation=0.4)
Makie.surface!(ax,x,y,z,colormap=:plasma)
fig