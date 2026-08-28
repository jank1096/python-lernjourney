using CUDA

CUDA.functional()
x=CUDA.rand(Float32, 1000,1000)
y = x .*2