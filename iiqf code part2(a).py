import numpy as np
from scipy.interpolate import interp1d
import matplotlib.pyplot as plt


maturity = np.array([
    0.5,
    1.0,
    2.0,
    3.0,
    5.0,
    7.0
])

sofr_rate = np.array([
    0.0410,   
    0.0420,   
    0.0435,   
    0.0445,   
    0.0460,   
    0.0475    
])



curve = interp1d(
    maturity,
    sofr_rate,
    kind='linear',
    fill_value='extrapolate'
)



grid = np.arange(0.5, 7.5, 0.5)

interpolated_rates = curve(grid)



discount_factors = np.exp(
    -interpolated_rates * grid
)



print("\nSOFR YIELD CURVE")
print("=" * 65)

print(
    f"{'Maturity':<15}"
    f"{'Zero Rate (%)':<20}"
    f"{'Discount Factor':<20}"
)

print("-" * 65)

for t, r, p in zip(
    grid,
    interpolated_rates,
    discount_factors
):

    print(
        f"{t:<15.1f}"
        f"{100*r:<20.4f}"
        f"{p:<20.6f}"
    )



plt.figure(figsize=(8,5))



plt.plot(
    maturity,
    100 * sofr_rate,
    'o',
    markersize=8,
    label='Observed SOFR Rates'
)



plt.plot(
    grid,
    100 * interpolated_rates,
    '-',
    linewidth=2,
    label='Linear Interpolated Curve'
)

plt.title("SOFR Yield Curve")

plt.xlabel("Maturity (Years)")
plt.ylabel("Zero Rate (%)")

plt.grid(True)
plt.legend()

plt.show()


