import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("data/firebase_clean.csv")

"""# Dataset shape
print("Dataset Shape:")
print(df.shape)

# Column names
print("\nColumn Names:")
print(df.columns.tolist())

# Data types
print("\nData Types:")
print(df.dtypes)

# Dataset information
print("\nDataset Information:")
df.info()

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe(include="all"))"""
# -----------------------------------------
# EDA STEP 2: COLUMN TYPE ANALYSIS
# -----------------------------------------

# Numerical columns
"""numerical_columns = df.select_dtypes(
    include=['int64', 'float64']
).columns.tolist()

print("\nNumerical Columns:")
for column in numerical_columns:
    print(column)

print("\nTotal Numerical Columns:", len(numerical_columns))


# Categorical columns
categorical_columns = df.select_dtypes(
    include=['object']
).columns.tolist()

print("\nCategorical Columns:")
for column in categorical_columns:
    print(column)

print("\nTotal Categorical Columns:", len(categorical_columns))


# Boolean columns
boolean_columns = df.select_dtypes(
    include=['bool']
).columns.tolist()

print("\nBoolean Columns:")
for column in boolean_columns:
    print(column)

print("\nTotal Boolean Columns:", len(boolean_columns))"""
# -----------------------------------------
# EDA STEP 3: INSPECT OBJECT COLUMNS
# -----------------------------------------

"""object_columns = df.select_dtypes(include=['object']).columns

for column in object_columns:
    print("\n" + "=" * 60)
    print(f"Column: {column}")
    print("=" * 60)
    print(df[column].value_counts(dropna=False).head(10))"""
# -----------------------------------------
# EDA STEP 4: SPECIFICATION AVAILABILITY
# -----------------------------------------

# Count "Not Available" values
"""not_available_count = (
    df.astype(str)
      .apply(lambda col: col.str.strip().eq("Not Available").sum())
)

# Calculate available values
available_count = len(df) - not_available_count

# Create summary table
availability_summary = pd.DataFrame({
    "Available": available_count,
    "Not Available": not_available_count
})

# Calculate availability percentage
availability_summary["Availability %"] = (
    availability_summary["Available"] / len(df) * 100
).round(2)

# Sort by availability
availability_summary = availability_summary.sort_values(
    by="Availability %",
    ascending=True
)

print("\nSpecification Availability Analysis:")
print(availability_summary)"""
"""# -----------------------------------------
# EDA STEP 5: NUMERICAL ANALYSIS
# -----------------------------------------

numerical_columns = [
    "Charging Time 0 100 Hr",
    "Price",
    "Battery Capacity kWh",
    "Top Speed kmph",
    "Range City km"
]

numerical_summary = df[numerical_columns].describe().T

print("\nNumerical Analysis:")
print(numerical_summary)"""
"""# -----------------------------------------
# EDA STEP 6: CATEGORICAL ANALYSIS
# -----------------------------------------

# 1. Vehicles by Brand
brand_counts = df["Brand"].value_counts()

print("\nVehicles by Brand:")
print(brand_counts)


# 2. Vehicles by Vehicle Type
vehicle_type_counts = df["Vehicle Type"].value_counts()

print("\nVehicles by Vehicle Type:")
print(vehicle_type_counts)


# 3. Vehicles by Category
category_counts = df["Category"].value_counts()

print("\nVehicles by Category:")
print(category_counts)


# 4. Vehicles by Launch Status
launch_status_counts = df["Launch Status"].value_counts()

print("\nVehicles by Launch Status:")
print(launch_status_counts)"""
"""# -----------------------------------------
# EDA STEP 7: CHARGING & DRIVETRAIN ANALYSIS
# -----------------------------------------

# Charging Type
charging_type_counts = df["Charging Type"].value_counts()

print("\nVehicles by Charging Type:")
print(charging_type_counts)


# Drive Type
drive_type_counts = df["Drive Type"].value_counts()

print("\nVehicles by Drive Type:")
print(drive_type_counts)"""
"""# -----------------------------------------
# EDA STEP 8: VEHICLE TYPE COMPARISON
# -----------------------------------------

vehicle_comparison = (
    df.groupby("Vehicle Type")[
        [
            "Price",
            "Battery Capacity kWh",
            "Top Speed kmph",
            "Range City km",
            "Charging Time 0 100 Hr"
        ]
    ]
    .agg(["count", "mean", "median", "min", "max"])
)

print("\nVehicle Type Comparison:")
print(vehicle_comparison)"""
"""# -----------------------------------------
# EDA STEP 8: VEHICLE TYPE COMPARISON
# -----------------------------------------

comparison_columns = [
    "Price",
    "Battery Capacity kWh",
    "Top Speed kmph",
    "Range City km",
    "Charging Time 0 100 Hr"
]

vehicle_comparison = (
    df.groupby("Vehicle Type")[comparison_columns]
      .agg(["count", "mean", "median", "min", "max"])
)

print("\nVehicle Type Comparison:")
print(vehicle_comparison.to_string())"""
# -----------------------------------------
# EDA STEP 8.1: INVESTIGATE EXTREME VALUES
# -----------------------------------------

"""max_bike_speed = df.loc[
    df["Vehicle Type"] == "Bike",
    "Top Speed kmph"
].max()

print("\nHighest Bike Top Speed:")
print(max_bike_speed)

print("\nVehicle(s) with Highest Bike Top Speed:")

print(
    df[
        (df["Vehicle Type"] == "Bike") &
        (df["Top Speed kmph"] == max_bike_speed)
    ][
        ["Brand", "Model", "Top Speed kmph", "Price", "Battery Capacity kWh"]
    ].to_string(index=False)
)"""
# -----------------------------------------
# EDA STEP 9: BATTERY CAPACITY VS RANGE
# -----------------------------------------

"""battery_range_correlation = df[
    ["Battery Capacity kWh", "Range City km"]
].corr()

print("\nBattery Capacity vs City Range Correlation:")
print(battery_range_correlation)"""
# -----------------------------------------
# EDA STEP 10: BATTERY CAPACITY VS PRICE
# -----------------------------------------

"""battery_price_correlation = df[
    ["Battery Capacity kWh", "Price"]
].corr()

print("\nBattery Capacity vs Price Correlation:")
print(battery_price_correlation)"""
# -----------------------------------------
# EDA STEP 11: PRICE VS CITY RANGE
# -----------------------------------------

"""price_range_correlation = df[
    ["Price", "Range City km"]
].corr()

print("\nPrice vs City Range Correlation:")
print(price_range_correlation)"""
# -----------------------------------------
# EDA STEP 12: PRICE VS TOP SPEED
# -----------------------------------------

"""price_speed_correlation = df[
    ["Price", "Top Speed kmph"]
].corr()

print("\nPrice vs Top Speed Correlation:")
print(price_speed_correlation)"""
# =========================================
# EDA STEP 13: PREPARE SPECIFICATION DATA
# =========================================

# 1. Create a backup copy of the cleaned dataset
"""df.to_csv("data/firebase_clean_backup.csv", index=False)

print("Backup created successfully:")
print("data/firebase_clean_backup.csv")


# 2. Create a separate EDA analysis copy
eda_df = df.copy()

print("\nEDA analysis copy created successfully.")
print("Original firebase_clean.csv remains unchanged.")


# 3. Define specification columns for further analysis
spec_columns = [
    "Range Highway km",
    "Motor Power Kw",
    "Torque Nm",
    "Ground Clearance mm",
    "Motor Power Ps",
    "Charging Time 0 80 Min",
    "Kerb Weight kg",
    "Seat Height mm",
    "Wheel Front Inch",
    "Wheel Rear Inch",
    "Wheelbase mm",
    "Wheel Size Inch",
    "Payload kg",
    "Certified Range km",
    "Peak Power",
    "Gradeability Percent"
]


# 4. Inspect the actual values in each specification column
for column in spec_columns:
    print("\n" + "=" * 60)
    print(f"Column: {column}")
    print("=" * 60)
    print(eda_df[column].unique()[:20])"""
# =========================================
# EDA STEP 14: CONVERT NUMERIC SPECIFICATIONS
# =========================================

"""numeric_spec_columns = [
    "Range Highway km",
    "Motor Power Kw",
    "Torque Nm",
    "Ground Clearance mm",
    "Motor Power Ps",
    "Charging Time 0 80 Min",
    "Kerb Weight kg",
    "Seat Height mm",
    "Wheel Front Inch",
    "Wheel Rear Inch",
    "Wheelbase mm",
    "Payload kg",
    "Certified Range km",
    "Gradeability Percent"
]"""

"""for column in numeric_spec_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

print("Converted specification columns:")
print(df[numeric_spec_columns].dtypes)"""

"""print("\nMissing values created by conversion:")
print(df[numeric_spec_columns].isna().sum()"""
# =========================================
# EDA STEP 15: SPECIFICATION SUMMARY
# =========================================

"""spec_summary = df[numeric_spec_columns].describe().T

print("\nNumerical Specification Summary:")
print(spec_summary.to_string())"""

# =========================================
# EDA STEP 15: NUMERICAL SPECIFICATION SUMMARY
# =========================================

"""numeric_spec_columns = [
    "Range Highway km",
    "Motor Power Kw",
    "Torque Nm",
    "Ground Clearance mm",
    "Motor Power Ps",
    "Charging Time 0 80 Min",
    "Kerb Weight kg",
    "Seat Height mm",
    "Wheel Front Inch",
    "Wheel Rear Inch",
    "Wheelbase mm",
    "Payload kg",
    "Certified Range km",
    "Gradeability Percent"
]

# Convert specification columns to numerical values
# "Not Available" becomes NaN only in memory
for column in numeric_spec_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Verify data types
print("\nData Types After Conversion:")
print(df[numeric_spec_columns].dtypes)

# Generate numerical summary
spec_summary = df[numeric_spec_columns].describe().T

print("\nNumerical Specification Summary:")
print(spec_summary.to_string())"""
# =========================================
# EDA STEP 16: SPECIFICATION BY VEHICLE TYPE
# =========================================

"""spec_columns_for_comparison = [
    "Motor Power Kw",
    "Torque Nm",
    "Ground Clearance mm",
    "Motor Power Ps",
    "Kerb Weight kg",
    "Seat Height mm",
    "Wheelbase mm",
    "Payload kg",
    "Certified Range km",
    "Range Highway km",
    "Gradeability Percent"
]

vehicle_spec_comparison = (
    df.groupby("Vehicle Type")[spec_columns_for_comparison]
      .agg(["count", "mean", "median", "min", "max"])
)

print("\nSpecification Comparison by Vehicle Type:")
print(vehicle_spec_comparison.to_string())"""
# =========================================
# EDA STEP 16: CHECK SPECIFICATION DATA TYPES
# =========================================

"""spec_columns_for_comparison = [
    "Motor Power Kw",
    "Torque Nm",
    "Ground Clearance mm",
    "Motor Power Ps",
    "Kerb Weight kg",
    "Seat Height mm",
    "Wheelbase mm",
    "Payload kg",
    "Certified Range km",
    "Range Highway km",
    "Gradeability Percent"
]

print("\nData Types Before Vehicle-Type Comparison:")
print(df[spec_columns_for_comparison].dtypes)

print("\nNon-Numeric Columns:")
print(
    df[spec_columns_for_comparison]
    .select_dtypes(exclude="number")
    .columns.tolist()
)"""
# =========================================
# EDA STEP 16: SPECIFICATION BY VEHICLE TYPE
# =========================================

"""spec_columns_for_comparison = [
    "Motor Power Kw",
    "Torque Nm",
    "Ground Clearance mm",
    "Motor Power Ps",
    "Kerb Weight kg",
    "Seat Height mm",
    "Wheelbase mm",
    "Payload kg",
    "Certified Range km",
    "Range Highway km",
    "Gradeability Percent"
]

# Convert specification columns to numeric for EDA
for column in spec_columns_for_comparison:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Compare specifications by vehicle type
vehicle_spec_comparison = (
    df.groupby("Vehicle Type")[spec_columns_for_comparison]
      .agg(["count", "mean", "median", "min", "max"])
)

print("\nSpecification Comparison by Vehicle Type:")
print(vehicle_spec_comparison.to_string())"""
# =========================================
# EDA STEP 17: EXTREME VALUE ANALYSIS
# =========================================

"""outlier_columns = [
    "Price",
    "Battery Capacity kWh",
    "Top Speed kmph",
    "Range City km",
    "Range Highway km",
    "Motor Power Kw",
    "Torque Nm"
]

for column in outlier_columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_bound) |
        (df[column] > upper_bound)
    ]

    print("\n" + "=" * 60)
    print(f"Column: {column}")
    print("=" * 60)
    print(f"Q1: {Q1}")
    print(f"Q3: {Q3}")
    print(f"IQR: {IQR}")
    print(f"Lower Bound: {lower_bound}")
    print(f"Upper Bound: {upper_bound}")
    print(f"Outlier Count: {len(outliers)}")"""
# =========================================
# EDA STEP 17: EXTREME VALUE ANALYSIS
# =========================================

"""outlier_columns = [
    "Price",
    "Battery Capacity kWh",
    "Top Speed kmph",
    "Range City km",
    "Range Highway km",
    "Motor Power Kw",
    "Torque Nm"
]

# Convert selected columns to numeric for EDA
# "Not Available" becomes NaN only in memory
for column in outlier_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# IQR-based outlier analysis
for column in outlier_columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_bound) |
        (df[column] > upper_bound)
    ]

    print("\n" + "=" * 60)
    print(f"Column: {column}")
    print("=" * 60)
    print(f"Q1: {Q1}")
    print(f"Q3: {Q3}")
    print(f"IQR: {IQR}")
    print(f"Lower Bound: {lower_bound}")
    print(f"Upper Bound: {upper_bound}")
    print(f"Outlier Count: {len(outliers)}")"""
    # =========================================
# EDA STEP 18: IDENTIFY PRICE OUTLIERS
# =========================================

"""column = "Price"

Q1 = df[column].quantile(0.25)
Q3 = df[column].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

price_outliers = df[
    (df[column] < lower_bound) |
    (df[column] > upper_bound)
][
    ["Brand", "Model", "Vehicle Type", "Price", "Battery Capacity kWh", "Range City km"]
].sort_values("Price", ascending=False)

print("\nPrice Outlier Vehicles:")
print(price_outliers.to_string(index=False))"""

# =========================================
# EDA STEP 19: IDENTIFY MOTOR POWER OUTLIERS
# =========================================

"""column = "Motor Power Kw"

Q1 = df[column].quantile(0.25)
Q3 = df[column].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

motor_power_outliers = df[
    (df[column] < lower_bound) |
    (df[column] > upper_bound)
][
    ["Brand", "Model", "Vehicle Type", "Motor Power Kw",
     "Motor Power Ps", "Price", "Battery Capacity kWh"]
].sort_values("Motor Power Kw", ascending=False)

print("\nMotor Power Outlier Vehicles:")
print(motor_power_outliers.to_string(index=False))"""
# =========================================
# EDA STEP 19: IDENTIFY MOTOR POWER OUTLIERS
# =========================================

"""column = "Motor Power Kw"

# Convert Motor Power Kw to numeric
df[column] = pd.to_numeric(df[column], errors="coerce")

# Calculate IQR
Q1 = df[column].quantile(0.25)
Q3 = df[column].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Identify outliers
motor_power_outliers = df[
    (df[column] < lower_bound) |
    (df[column] > upper_bound)
][
    [
        "Brand",
        "Model",
        "Vehicle Type",
        "Motor Power Kw",
        "Motor Power Ps",
        "Price",
        "Battery Capacity kWh"
    ]
].sort_values(
    "Motor Power Kw",
    ascending=False
)

print("\nMotor Power Outlier Analysis:")
print(f"Q1: {Q1}")
print(f"Q3: {Q3}")
print(f"IQR: {IQR}")
print(f"Lower Bound: {lower_bound}")
print(f"Upper Bound: {upper_bound}")
print(f"Outlier Count: {len(motor_power_outliers)}")

print("\nMotor Power Outlier Vehicles:")
print(motor_power_outliers.to_string(index=False))"""
# =========================================
# EDA STEP 20: IDENTIFY TORQUE OUTLIERS
# =========================================

"""column = "Torque Nm"

# Convert Torque to numeric
df[column] = pd.to_numeric(df[column], errors="coerce")

# Calculate IQR
Q1 = df[column].quantile(0.25)
Q3 = df[column].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Identify outliers
torque_outliers = df[
    (df[column] < lower_bound) |
    (df[column] > upper_bound)
][
    [
        "Brand",
        "Model",
        "Vehicle Type",
        "Torque Nm",
        "Motor Power Kw",
        "Price",
        "Battery Capacity kWh"
    ]
].sort_values(
    "Torque Nm",
    ascending=False
)

print("\nTorque Outlier Analysis:")
print(f"Q1: {Q1}")
print(f"Q3: {Q3}")
print(f"IQR: {IQR}")
print(f"Lower Bound: {lower_bound}")
print(f"Upper Bound: {upper_bound}")
print(f"Outlier Count: {len(torque_outliers)}")

print("\nTorque Outlier Vehicles:")
print(torque_outliers.to_string(index=False))"""
# =========================================================
# FINAL DATA QUALITY CHECK
# =========================================================

print("\n" + "=" * 60)
print("FINAL DATA QUALITY CHECK")
print("=" * 60)

# 1. Dataset shape
print("\n1. Dataset Shape:")
print(df.shape)

# 2. Missing values
print("\n2. Missing Values:")
missing_values = df.isnull().sum()

if missing_values.sum() == 0:
    print("No missing values found.")
else:
    print(
        missing_values[
            missing_values > 0
        ].sort_values(ascending=False)
    )

# 3. Duplicate rows
print("\n3. Duplicate Rows:")
duplicates = df.duplicated().sum()
print(duplicates)

# 4. Data types
print("\n4. Data Types:")
print(df.dtypes)

# 5. Numeric columns
print("\n5. Numeric Columns:")
print(
    df.select_dtypes(
        include=["int64", "float64"]
    ).columns.tolist()
)

# 6. Categorical columns
print("\n6. Categorical Columns:")
print(
    df.select_dtypes(
        include=["object"]
    ).columns.tolist()
)

# 7. Boolean columns
print("\n7. Boolean Columns:")
print(
    df.select_dtypes(
        include=["bool"]
    ).columns.tolist()
)

# 8. Infinite values
print("\n8. Infinite Values:")

numeric_df = df.select_dtypes(
    include=["int64", "float64"]
)

infinite_values = (
    numeric_df
    .isin([float("inf"), float("-inf")])
    .sum()
    .sum()
)

print(infinite_values)

# 9. Price validation
print("\n9. Price Validation:")

if (df["Price"] < 0).any():
    print("Warning: Negative prices found.")
else:
    print("No negative prices found.")

# 10. Battery capacity validation
print("\n10. Battery Capacity Validation:")

if (df["Battery Capacity kWh"] < 0).any():
    print("Warning: Negative battery capacities found.")
else:
    print("No negative battery capacities found.")

# 11. Vehicle type validation
print("\n11. Vehicle Type Values:")
print(
    df["Vehicle Type"].value_counts()
)

# 12. Launch status validation
print("\n12. Launch Status Values:")
print(
    df["Launch Status"].value_counts()
)

# 13. Final summary
print("\n" + "=" * 60)
print("FINAL CHECK COMPLETED")
print("=" * 60)

print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")
print(f"Duplicate Rows: {duplicates}")
print(f"Infinite Values: {infinite_values}")