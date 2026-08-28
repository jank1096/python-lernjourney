using Flux

model = Chain(
    Conv((3,3), 1 => 8, relu),
    MaxPool((2,2)),
    Flux.flatten,
    Dense(8 * 13 *13 => 2)
)

