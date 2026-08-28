using Flux

model = Chain(
    Dense(2 => 8, relu),
    Dense(8 => 4, relu),
    Dense(4 => 1)
)

model(rand(Float32,2,5))