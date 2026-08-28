using  Base: pi, sqrt
test = "Hello World"

println(pi)
println(sqrt(100))

# pi = 3
# sqrt = 4

# println(pi)
# println(sqrt)

quadratic(x) = x^2+2x+1

println(quadratic(6))

function f(x,y)
    x+y
end

println(f(5,9))

a =[3,4,5,6]
b = 4

function f2(x,y)
    x[1] = 55
    y = 71 + y
    return y
end

println(f2(a,b))

println(a)
println(b)

function g(x,y)::Int8
    return x *y
end

println(g(5,6))

println(typeof(g(5,6)))

function f3(x,y)
    return x-y
    x+y
end

println(f3(5,2))

function sayHello(name)
    println("Hello $name")
    return nothing
end

sayHello("Mirko")


function tupi(a,b)
    a+b,a*b
end

q,w = tupi(8,3)
println(q)
println(w)

person1 = (name = "Mirko", age = 28, city = "cologne", zip = 52321)
println(person1.age)

person = Dict("name"=>"Rosa","alter"=>35)

println(person["name"])

struct Mitarbeiter
    name::String
    gehalt::Float64 
end

m1 = Mitarbeiter("Ali",4200.0)
println(m1.gehalt)

