import argparse
import math

parser = argparse.ArgumentParser(add_help=False)

parser.add_argument("function")
parser.add_argument("-x", type=float, default=1.13)
parser.add_argument("-h", type=float, default=0.00001)
parser.add_argument("-n", type=int, default=100)
parser.add_argument("-e", type=float, default=0.000001)
parser.add_argument("--help", action="help")

args = parser.parse_args()

def f(x):
    return eval(args.function, {"__builtins__": {}, **vars(math), "x": x})

x = args.x

for i in range(args.n):
    derivative = (f(x + args.h) - f(x)) / (args.h)
    x_new = x - f(x) / derivative

    if abs(x_new - x) < args.e:
        x = x_new
        break

    x = x_new

print("Root:", x)
print("Iterations:", i + 1)
print("f(x):", f(x))
