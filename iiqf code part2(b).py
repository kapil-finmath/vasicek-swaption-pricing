import numpy as np
from scipy.stats import norm


notional = 100

T = 2.0

sigma = 0.15


K = 0.045


F = 0.047



payment_times = np.arange(2.5, 7.5, 0.5)


r = 0.045

discount_factors = np.exp(-r * payment_times)

A = 0.5 * np.sum(discount_factors)



d1 = (
    np.log(F / K)
    + 0.5 * sigma**2 * T
) / (sigma * np.sqrt(T))

d2 = d1 - sigma * np.sqrt(T)

swaption_price = (
    notional
    * A
    * (
        F * norm.cdf(d1)
        - K * norm.cdf(d2)
    )
)



print("European Swaption Price")
print("-----------------------")

print(f"Forward Swap Rate : {100*F:.4f}%")
print(f"Strike Rate       : {100*K:.4f}%")
print(f"Volatility        : {100*sigma:.2f}%")
print(f"Annuity Factor    : {A:.6f}")

print()
print(f"Swaption Value = {swaption_price:.6f}")
