import numpy as np



a = 0.085459
b = 0.061471
sigma = 0.006481

r0 = 0.04



def vasicek_bond_price(r0, a, b, sigma, T):

    B = (1 - np.exp(-a*T))/a

    A = np.exp(
        (b - sigma**2/(2*a**2))*(B - T)
        - (sigma**2 * B**2)/(4*a)
    )

    return A*np.exp(-B*r0)



discount_factors = []

for T in range(1, 6):

    P = vasicek_bond_price(
        r0,
        a,
        b,
        sigma,
        T
    )

    discount_factors.append(P)



numerator = 1 - discount_factors[-1]

denominator = sum(discount_factors)

swap_rate = numerator / denominator



print("Discount Factors")

for i, p in enumerate(discount_factors, start=1):
    print(f"P(0,{i}) = {p:.6f}")

print("\nSwap Rate")
print("---------")
print(f"S = {swap_rate:.6%}")
