import numpy as np


a = 0.085459
b = 0.061471
sigma = 0.006481

r0 = 0.04

K = 980
FV = 1000

T_expiry = 4
T_bond = 5

n_paths = 50000



def vasicek_bond_price(rt, a, b, sigma, tau):

    B = (1 - np.exp(-a*tau))/a

    A = np.exp(
        (b - sigma**2/(2*a**2))*(B - tau)
        - (sigma**2 * B**2)/(4*a)
    )

    return A*np.exp(-B*rt)



payoffs = []

for _ in range(n_paths):

    z = np.random.normal()

    mean = (
        b
        + (r0-b)*np.exp(-a*T_expiry)
    )

    variance = (
        sigma**2
        * (1-np.exp(-2*a*T_expiry))
        / (2*a)
    )

    r4 = mean + np.sqrt(variance)*z

    
    P45 = vasicek_bond_price(
        r4,
        a,
        b,
        sigma,
        1.0
    )

    bond_value = FV * P45

    payoff = max(
        bond_value - K,
        0
    )

    payoffs.append(payoff)



P04 = vasicek_bond_price(
    r0,
    a,
    b,
    sigma,
    4.0
)

option_price = P04 * np.mean(payoffs)



print("European Bond Call Option")
print("-------------------------")

print(f"Option Price = ${option_price:.4f}")
