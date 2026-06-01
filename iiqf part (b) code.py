import numpy as np


a = 0.085459
b = 0.061471
sigma = 0.006481

# Current short rate
r0 = 0.04

# Bond maturity
T = 5.0



B = (1 - np.exp(-a * T)) / a



A = np.exp(
    (b - sigma**2/(2*a**2)) * (B - T)
    - (sigma**2 * B**2)/(4*a)
)


P = A * np.exp(-B * r0)



print("VASICEK ZERO COUPON BOND PRICE")
print("--------------------------------")
print(f"a      = {a:.6f}")
print(f"b      = {b:.6f}")
print(f"sigma  = {sigma:.6f}")
print(f"r0     = {r0:.4f}")
print(f"T      = {T:.1f}")

print("\nIntermediate Values")
print("-------------------")
print(f"B(0,T) = {B:.6f}")
print(f"A(0,T) = {A:.6f}")

print("\nFinal Result")
print("------------")
print(f"P(0,{int(T)}) = {P:.6f}")
