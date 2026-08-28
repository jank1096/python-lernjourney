using MLJ
using DataFrames

X,y = @load_iris

@show schema(X)
@show scitype(y)

DecisionTreeClassifier = @load DecisionTreeClassifier pkg=DecisionTree
model = DecisionTreeClassifier(max_depth=3)

# Train-Test teilen (70/30)
train, test = partition(eachindex(y), 0.7, shuffle = true,rng=42)

# Machine Erstellen und Trainieren
mach = machine(model,X,y)
fit!(mach,rows=train)

# Prediction
y_hat = predict(mach, rows=test)
y_mod = predict_mode(mach, rows=test)

acc = accuracy(y_mod, y[test])
loss= cross_entropy(y_hat, y[test])

println("Accuracy: $(round(acc, digits=3))")
println("Loss: $loss")
