import numpy as np

a = 0.085459
b = 0.061471
sigma = 0.006481

r0 = 0.04

T = 5.0

# Monthly time step
dt = 1.0 / 12.0

n_steps = int(T / dt)

# Number of Monte Carlo paths
n_paths = 50000


discount_factors = np.zeros(n_paths)

for i in range(n_paths):

    r = r0

    integral = 0.0

    for j in range(n_steps):

        z = np.random.normal()

        # Exact Vasicek transition

        mean = b + (r - b) * np.exp(-a * dt)

        variance = (
            sigma**2
            * (1 - np.exp(-2 * a * dt))
            / (2 * a)
        )

        r_next = mean + np.sqrt(variance) * z

        # Approximate integral

        integral += r * dt

        r = r_next

    discount_factors[i] = np.exp(-integral)

bond_price_mc = np.mean(discount_factors)

std_error = (
    np.std(discount_factors, ddof=1)
    / np.sqrt(n_paths)
)

bond_price_analytic = 0.803043


print("MONTE CARLO VASICEK BOND PRICING")
print("--------------------------------")

print(f"Number of Paths = {n_paths:,}")
print(f"Time Steps      = {n_steps}")

print("\nResults")
print("-------")

print(f"Analytical Price = {bond_price_analytic:.6f}")
print(f"Monte Carlo Price= {bond_price_mc:.6f}")
print(f"Std Error        = {std_error:.6f}")

error_pct = (
    abs(bond_price_mc - bond_price_analytic)
    / bond_price_analytic
    * 100
)

print(f"Percentage Error = {error_pct:.4f}%")