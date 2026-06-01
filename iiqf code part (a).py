import pandas as pd
import numpy as np
import statsmodels.api as sm

print("Starting Vasicek calibration...")


url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=FEDFUNDS"

try:
    df = pd.read_csv(url)
    print("Data downloaded successfully.")
except Exception as e:
    print("Error downloading data:")
    print(e)
    raise

print("\nFirst 5 rows:")
print(df.head())

print("\nOriginal Columns:")
print(df.columns)

# Rename columns

df.columns = ["Date", "Rate"]

# Convert rate to numeric

df["Rate"] = pd.to_numeric(df["Rate"], errors="coerce")

# Convert percent to decimal

df["Rate"] = df["Rate"] / 100.0

# Remove missing values

df = df.dropna()

print("\nNumber of observations:", len(df))


df = df.tail(120)

print("Observations used for calibration:", len(df))

# =====================================================
# STEP 4 : Construct Regression Variables
# =====================================================

rates = df["Rate"].values

r_t = rates[:-1]
r_next = rates[1:]

dt = 1 / 12.0

X = sm.add_constant(r_t)
y = r_next


print("\nRunning OLS regression...")

model = sm.OLS(y, X).fit()

beta = model.params[0]
alpha = model.params[1]

print("\nAR(1) PARAMETERS")
print("------------------")
print("alpha =", alpha)
print("beta  =", beta)


a = (1 - alpha) / dt

b = beta / (a * dt)

residuals = model.resid

sigma = np.std(residuals, ddof=1) / np.sqrt(dt)



print("\nVASICEK PARAMETERS")
print("------------------")
print(f"a     = {a:.6f}")
print(f"b     = {b:.6f}")
print(f"sigma = {sigma:.6f}")



print("\nREGRESSION SUMMARY")
print("------------------")

print(model.summary())

print("\nCalibration Complete.")
