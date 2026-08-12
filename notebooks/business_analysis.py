import pandas as pd


# =========================================================
# LOAD DATA
# =========================================================

df = pd.read_csv("data/firebase_clean.csv")


# =========================================================
# HELPER FUNCTION
# =========================================================

def print_section(number, title):
    print("\n" + "=" * 75)
    print(f"{number}. {title}")
    print("=" * 75)


# =========================================================
# CONVERT NUMERICAL COLUMNS
# =========================================================

numeric_columns = [
    "Price",
    "Battery Capacity kWh",
    "Top Speed kmph",
    "Range City km",
    "Range Highway km",
    "Charging Time 0 100 Hr",
    "Motor Power Kw",
    "Motor Power Ps",
    "Torque Nm",
    "Certified Range km",
    "Gradeability Percent"
]

for column in numeric_columns:

    if column in df.columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )


# =========================================================
# 1. MOST AFFORDABLE EVs
# =========================================================

print_section(
    1,
    "Which EVs are the Most Affordable?"
)

affordable = (
    df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Price",
            "Battery Capacity kWh",
            "Range City km"
        ]
    ]
    .dropna(subset=["Price"])
    .sort_values("Price")
    .head(5)
)

print(
    affordable.to_string(index=False)
)


# =========================================================
# 2. HIGHEST CITY RANGE
# =========================================================

print_section(
    2,
    "Which EVs Have the Highest City Range?"
)

highest_city_range = (
    df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Range City km",
            "Battery Capacity kWh",
            "Price"
        ]
    ]
    .dropna(subset=["Range City km"])
    .sort_values(
        "Range City km",
        ascending=False
    )
    .head(5)
)

print(
    highest_city_range.to_string(
        index=False
    )
)


# =========================================================
# 3. HIGHEST HIGHWAY RANGE
# =========================================================

print_section(
    3,
    "Which EVs Have the Highest Highway Range?"
)

highest_highway_range = (
    df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Range Highway km",
            "Battery Capacity kWh",
            "Price"
        ]
    ]
    .dropna(
        subset=["Range Highway km"]
    )
    .sort_values(
        "Range Highway km",
        ascending=False
    )
    .head(5)
)

print(
    highest_highway_range.to_string(
        index=False
    )
)


# =========================================================
# 4. BEST RANGE FOR PRICE
# =========================================================

print_section(
    4,
    "Which EVs Provide the Best Range for Their Price?"
)

df["Range per Lakh"] = (
    df["Range City km"]
    /
    (df["Price"] / 100000)
)

best_range_price = (
    df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Price",
            "Range City km",
            "Range per Lakh"
        ]
    ]
    .dropna(
        subset=["Range per Lakh"]
    )
    .sort_values(
        "Range per Lakh",
        ascending=False
    )
    .head(5)
)

print(
    best_range_price.to_string(
        index=False
    )
)


# =========================================================
# 5. BEST BATTERY EFFICIENCY
# =========================================================

print_section(
    5,
    "Which EVs Provide the Best Battery Efficiency?"
)

df["Range per kWh"] = (
    df["Range City km"]
    /
    df["Battery Capacity kWh"]
)

best_efficiency = (
    df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Battery Capacity kWh",
            "Range City km",
            "Range per kWh",
            "Price"
        ]
    ]
    .dropna(
        subset=["Range per kWh"]
    )
    .sort_values(
        "Range per kWh",
        ascending=False
    )
    .head(5)
)

print(
    best_efficiency.to_string(
        index=False
    )
)


# =========================================================
# 6. BEST OVERALL VALUE
# =========================================================

print_section(
    6,
    "Which EVs Offer the Best Overall Value?"
)

value_df = df.copy()


# Price Score
value_df["Price Score"] = (
    1 -
    (
        (
            value_df["Price"]
            -
            value_df["Price"].min()
        )
        /
        (
            value_df["Price"].max()
            -
            value_df["Price"].min()
        )
    )
)


# Range Score
value_df["Range Score"] = (
    (
        value_df["Range City km"]
        -
        value_df["Range City km"].min()
    )
    /
    (
        value_df["Range City km"].max()
        -
        value_df["Range City km"].min()
    )
)


# Battery Score
value_df["Battery Score"] = (
    (
        value_df["Battery Capacity kWh"]
        -
        value_df["Battery Capacity kWh"].min()
    )
    /
    (
        value_df["Battery Capacity kWh"].max()
        -
        value_df["Battery Capacity kWh"].min()
    )
)


# Performance Score
value_df["Performance Score"] = (
    (
        value_df["Top Speed kmph"]
        -
        value_df["Top Speed kmph"].min()
    )
    /
    (
        value_df["Top Speed kmph"].max()
        -
        value_df["Top Speed kmph"].min()
    )
)


# Overall Value Score
value_df["Overall Value Score"] = (
    value_df["Price Score"] * 0.40
    +
    value_df["Range Score"] * 0.30
    +
    value_df["Battery Score"] * 0.15
    +
    value_df["Performance Score"] * 0.15
)


best_value = (
    value_df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Price",
            "Range City km",
            "Battery Capacity kWh",
            "Top Speed kmph",
            "Overall Value Score"
        ]
    ]
    .dropna(
        subset=["Overall Value Score"]
    )
    .sort_values(
        "Overall Value Score",
        ascending=False
    )
    .head(5)
)

print(
    best_value.to_string(
        index=False
    )
)


# =========================================================
# 7. MOST AFFORDABLE VEHICLE TYPE
# =========================================================

print_section(
    7,
    "Which Vehicle Type Is the Most Affordable?"
)

vehicle_type_price = (
    df.groupby("Vehicle Type")["Price"]
    .mean()
    .sort_values()
)

print(
    vehicle_type_price.to_string()
)


# =========================================================
# 8. VEHICLE TYPE WITH BEST RANGE
# =========================================================

print_section(
    8,
    "Which Vehicle Type Has the Best Average City Range?"
)

vehicle_type_range = (
    df.groupby("Vehicle Type")["Range City km"]
    .mean()
    .sort_values(
        ascending=False
    )
)

print(
    vehicle_type_range.to_string()
)


# =========================================================
# 9. BRANDS WITH BEST AVERAGE RANGE
# =========================================================

print_section(
    9,
    "Which Brands Offer the Best Average City Range?"
)

brand_range = (
    df.groupby("Brand")["Range City km"]
    .agg(
        Average_Range="mean",
        Vehicle_Count="count"
    )
)

# Only consider brands with at least 2 vehicles
brand_range = (
    brand_range[
        brand_range["Vehicle_Count"] >= 2
    ]
    .sort_values(
        "Average_Range",
        ascending=False
    )
)

print(
    brand_range
    .head(10)
    .round(2)
    .to_string()
)


# =========================================================
# 10. MOST AFFORDABLE BRANDS
# =========================================================

print_section(
    10,
    "Which Brands Offer the Most Affordable EVs?"
)

brand_price = (
    df.groupby("Brand")["Price"]
    .agg(
        Average_Price="mean",
        Vehicle_Count="count"
    )
)

# Only consider brands with at least 2 vehicles
brand_price = (
    brand_price[
        brand_price["Vehicle_Count"] >= 2
    ]
    .sort_values(
        "Average_Price"
    )
)

print(
    brand_price
    .head(10)
    .round(2)
    .to_string()
)


# =========================================================
# 11. HIGHEST BATTERY CAPACITY
# =========================================================

print_section(
    11,
    "Which EVs Have the Highest Battery Capacity?"
)

highest_battery = (
    df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Battery Capacity kWh",
            "Range City km",
            "Price"
        ]
    ]
    .dropna(
        subset=[
            "Battery Capacity kWh"
        ]
    )
    .sort_values(
        "Battery Capacity kWh",
        ascending=False
    )
    .head(5)
)

print(
    highest_battery.to_string(
        index=False
    )
)


# =========================================================
# 12. HIGHEST TOP SPEED
# =========================================================

print_section(
    12,
    "Which EVs Have the Highest Top Speed?"
)

highest_speed = (
    df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Top Speed kmph",
            "Motor Power Kw",
            "Price"
        ]
    ]
    .dropna(
        subset=[
            "Top Speed kmph"
        ]
    )
    .sort_values(
        "Top Speed kmph",
        ascending=False
    )
    .head(5)
)

print(
    highest_speed.to_string(
        index=False
    )
)


# =========================================================
# 13. HIGHEST MOTOR POWER
# =========================================================

print_section(
    13,
    "Which EVs Have the Highest Motor Power?"
)

highest_power = (
    df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Motor Power Kw",
            "Top Speed kmph",
            "Price"
        ]
    ]
    .dropna(
        subset=[
            "Motor Power Kw"
        ]
    )
    .sort_values(
        "Motor Power Kw",
        ascending=False
    )
    .head(5)
)

print(
    highest_power.to_string(
        index=False
    )
)


# =========================================================
# 14. HIGHEST TORQUE
# =========================================================

print_section(
    14,
    "Which EVs Have the Highest Torque?"
)

highest_torque = (
    df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Torque Nm",
            "Motor Power Kw",
            "Price"
        ]
    ]
    .dropna(
        subset=[
            "Torque Nm"
        ]
    )
    .sort_values(
        "Torque Nm",
        ascending=False
    )
    .head(5)
)

print(
    highest_torque.to_string(
        index=False
    )
)


# =========================================================
# 15. BEST PERFORMANCE FOR PRICE
# =========================================================

print_section(
    15,
    "Which EVs Offer the Best Performance-to-Price Ratio?"
)

df["Performance per Lakh"] = (
    (
        df["Top Speed kmph"]
        *
        df["Motor Power Kw"]
    )
    /
    (df["Price"] / 100000)
)

performance_value = (
    df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Price",
            "Top Speed kmph",
            "Motor Power Kw",
            "Performance per Lakh"
        ]
    ]
    .dropna(
        subset=[
            "Performance per Lakh"
        ]
    )
    .sort_values(
        "Performance per Lakh",
        ascending=False
    )
    .head(5)
)

print(
    performance_value.to_string(
        index=False
    )
)


# =========================================================
# 16. FASTEST CHARGING
# =========================================================

print_section(
    16,
    "Which EVs Have the Fastest Charging Time?"
)

fastest_charging = (
    df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Charging Time 0 100 Hr",
            "Range City km",
            "Battery Capacity kWh",
            "Price"
        ]
    ]
    .dropna(
        subset=[
            "Charging Time 0 100 Hr"
        ]
    )
    .sort_values(
        "Charging Time 0 100 Hr"
    )
    .head(5)
)

print(
    fastest_charging.to_string(
        index=False
    )
)


# =========================================================
# 17. LONG RANGE + FAST CHARGING
# =========================================================

print_section(
    17,
    "Which EVs Combine Long Range with Fast Charging?"
)

range_charging = (
    df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Range City km",
            "Charging Time 0 100 Hr",
            "Battery Capacity kWh",
            "Price"
        ]
    ]
    .dropna(
        subset=[
            "Range City km",
            "Charging Time 0 100 Hr"
        ]
    )
    .copy()
)

range_charging["Range Charging Score"] = (
    range_charging["Range City km"]
    /
    range_charging["Charging Time 0 100 Hr"]
)

best_range_charging = (
    range_charging
    .sort_values(
        "Range Charging Score",
        ascending=False
    )
    .head(5)
)

print(
    best_range_charging.to_string(
        index=False
    )
)


# =========================================================
# 18. BEST EVs FOR CITY COMMUTING
# =========================================================

print_section(
    18,
    "Which EVs Are Best Suited for City Commuting?"
)

city_df = df[
    df["Vehicle Type"].isin(
        ["Scooter", "Bike"]
    )
].copy()

city_df["City Value Score"] = (
    (
        city_df["Range City km"]
        /
        city_df["Price"]
    )
    * 100000
)

best_city = (
    city_df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Price",
            "Range City km",
            "Battery Capacity kWh",
            "Top Speed kmph",
            "City Value Score"
        ]
    ]
    .dropna(
        subset=[
            "City Value Score"
        ]
    )
    .sort_values(
        "City Value Score",
        ascending=False
    )
    .head(5)
)

print(
    best_city.to_string(
        index=False
    )
)


# =========================================================
# 19. BEST EVs FOR LONG-DISTANCE TRAVEL
# =========================================================

print_section(
    19,
    "Which EVs Are Best Suited for Long-Distance Travel?"
)

long_distance = (
    df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Range City km",
            "Range Highway km",
            "Battery Capacity kWh",
            "Price"
        ]
    ]
    .dropna(
        subset=[
            "Range City km",
            "Range Highway km"
        ]
    )
    .copy()
)

long_distance["Long Distance Score"] = (
    (
        long_distance["Range Highway km"]
        * 0.60
    )
    +
    (
        long_distance["Range City km"]
        * 0.40
    )
)

best_long_distance = (
    long_distance
    .sort_values(
        "Long Distance Score",
        ascending=False
    )
    .head(5)
)

print(
    best_long_distance.to_string(
        index=False
    )
)


# =========================================================
# 20. BEST OVERALL EV COMBINATION
# =========================================================

print_section(
    20,
    "Which EVs Offer the Best Overall Combination?"
)

final_df = df.copy()


# ---------------------------------------------------------
# Price Score
# ---------------------------------------------------------

final_df["Price Score"] = (
    1 -
    (
        (
            final_df["Price"]
            -
            final_df["Price"].min()
        )
        /
        (
            final_df["Price"].max()
            -
            final_df["Price"].min()
        )
    )
)


# ---------------------------------------------------------
# Range Score
# ---------------------------------------------------------

final_df["Range Score"] = (
    (
        final_df["Range City km"]
        -
        final_df["Range City km"].min()
    )
    /
    (
        final_df["Range City km"].max()
        -
        final_df["Range City km"].min()
    )
)


# ---------------------------------------------------------
# Battery Score
# ---------------------------------------------------------

final_df["Battery Score"] = (
    (
        final_df["Battery Capacity kWh"]
        -
        final_df["Battery Capacity kWh"].min()
    )
    /
    (
        final_df["Battery Capacity kWh"].max()
        -
        final_df["Battery Capacity kWh"].min()
    )
)


# ---------------------------------------------------------
# Performance Score
# ---------------------------------------------------------

final_df["Performance Score"] = (
    (
        final_df["Top Speed kmph"]
        -
        final_df["Top Speed kmph"].min()
    )
    /
    (
        final_df["Top Speed kmph"].max()
        -
        final_df["Top Speed kmph"].min()
    )
)


# ---------------------------------------------------------
# Overall Score
# ---------------------------------------------------------

final_df["Overall Score"] = (
    final_df["Price Score"] * 0.35
    +
    final_df["Range Score"] * 0.30
    +
    final_df["Battery Score"] * 0.15
    +
    final_df["Performance Score"] * 0.20
)


best_overall = (
    final_df[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Price",
            "Battery Capacity kWh",
            "Range City km",
            "Top Speed kmph",
            "Overall Score"
        ]
    ]
    .dropna(
        subset=[
            "Overall Score"
        ]
    )
    .sort_values(
        "Overall Score",
        ascending=False
    )
    .head(10)
)

print(
    best_overall.to_string(
        index=False
    )
)


# =========================================================
# FINAL SUMMARY
# =========================================================

print("\n" + "=" * 75)
print("BUSINESS ANALYSIS COMPLETED")
print("=" * 75)

print(
    "\n20 valuable business questions "
    "were analyzed successfully."
)

print("\nAnalysis Areas:")

print("1. Price and affordability")
print("2. Battery and range")
print("3. Vehicle type comparison")
print("4. Brand analysis")
print("5. Performance analysis")
print("6. Charging analysis")
print("7. City commuting")
print("8. Long-distance travel")
print("9. Value-for-money analysis")
print("10. Overall EV ranking")

print(
    "\nBusiness analysis completed successfully."
)