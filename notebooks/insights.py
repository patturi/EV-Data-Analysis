import pandas as pd


# =========================================================
# LOAD DATA
# =========================================================

df_raw = pd.read_csv("data/firebase_clean.csv")

# Working copy for numerical analysis
df = df_raw.copy()


# =========================================================
# HELPER FUNCTION
# =========================================================

def print_section(title):

    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


# =========================================================
# IMPORTANT NUMERICAL COLUMNS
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
    "Ground Clearance mm",
    "Kerb Weight kg",
    "Seat Height mm",
    "Wheelbase mm",
    "Payload kg",
    "Certified Range km",
    "Gradeability Percent",
    "Charging Time 0 80 Min"
]


# =========================================================
# CONVERT NUMERICAL COLUMNS
# =========================================================

for column in numeric_columns:

    if column in df.columns:

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )


# =========================================================
# 1. OVERALL DATASET INSIGHTS
# =========================================================

print_section("1. OVERALL DATASET INSIGHTS")

total_vehicles = len(df)

total_brands = df["Brand"].nunique()

vehicle_type_counts = (
    df["Vehicle Type"]
    .value_counts()
)

launch_status_counts = (
    df["Launch Status"]
    .value_counts()
)

print(f"Total Vehicles: {total_vehicles}")

print(f"Total Brands: {total_brands}")

print("\nVehicle Type Distribution:")
print(vehicle_type_counts)

print("\nLaunch Status Distribution:")
print(launch_status_counts)

print(
    f"\nAverage Price: "
    f"₹{df['Price'].mean():,.2f}"
)

print(
    f"Average Battery Capacity: "
    f"{df['Battery Capacity kWh'].mean():.2f} kWh"
)

print(
    f"Average City Range: "
    f"{df['Range City km'].mean():.2f} km"
)

print(
    f"Average Top Speed: "
    f"{df['Top Speed kmph'].mean():.2f} km/h"
)


# =========================================================
# 2. VEHICLE TYPE INSIGHTS
# =========================================================

print_section("2. VEHICLE TYPE INSIGHTS")

print("Vehicle Counts:")

print(vehicle_type_counts)

vehicle_type_summary = (
    df.groupby("Vehicle Type")
    .agg(
        Vehicles=("Model", "count"),
        Average_Price=("Price", "mean"),
        Average_Battery=("Battery Capacity kWh", "mean"),
        Average_City_Range=("Range City km", "mean"),
        Average_Top_Speed=("Top Speed kmph", "mean")
    )
    .round(2)
)

print("\nVehicle Type Comparison:")

print(vehicle_type_summary)

largest_vehicle_type = (
    vehicle_type_counts.idxmax()
)

print(
    f"\nMost common vehicle type: "
    f"{largest_vehicle_type}"
)


# =========================================================
# 3. BRAND INSIGHTS
# =========================================================

print_section("3. BRAND INSIGHTS")

brand_counts = (
    df["Brand"]
    .value_counts()
)

print("Top 10 Brands by Vehicle Count:")

print(
    brand_counts.head(10)
)

top_brand = brand_counts.idxmax()

top_brand_count = brand_counts.max()

print(
    f"\nLeading Brand: "
    f"{top_brand}"
)

print(
    f"Vehicles from Leading Brand: "
    f"{top_brand_count}"
)


brand_average_price = (
    df.groupby("Brand")["Price"]
    .mean()
    .sort_values(
        ascending=False
    )
)

print(
    "\nTop 10 Brands by Average Price:"
)

print(
    brand_average_price
    .head(10)
    .round(2)
)


# =========================================================
# 4. PRICING INSIGHTS
# =========================================================

print_section("4. PRICING INSIGHTS")

print(
    f"Minimum Price: "
    f"₹{df['Price'].min():,.0f}"
)

print(
    f"Maximum Price: "
    f"₹{df['Price'].max():,.0f}"
)

print(
    f"Average Price: "
    f"₹{df['Price'].mean():,.0f}"
)

print(
    f"Median Price: "
    f"₹{df['Price'].median():,.0f}"
)

most_expensive = df.loc[
    df["Price"].idxmax()
]

print("\nMost Expensive Vehicle:")

print(
    most_expensive[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Price"
        ]
    ]
)


# =========================================================
# 5. BATTERY & RANGE INSIGHTS
# =========================================================

print_section("5. BATTERY & RANGE INSIGHTS")

print(
    f"Average Battery Capacity: "
    f"{df['Battery Capacity kWh'].mean():.2f} kWh"
)

print(
    f"Maximum Battery Capacity: "
    f"{df['Battery Capacity kWh'].max():.2f} kWh"
)

print(
    f"Average City Range: "
    f"{df['Range City km'].mean():.2f} km"
)

print(
    f"Maximum City Range: "
    f"{df['Range City km'].max():.2f} km"
)

highest_range_vehicle = df.loc[
    df["Range City km"].idxmax()
]

print("\nVehicle with Highest City Range:")

print(
    highest_range_vehicle[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Range City km",
            "Battery Capacity kWh",
            "Price"
        ]
    ]
)

battery_range_correlation = (
    df[
        [
            "Battery Capacity kWh",
            "Range City km"
        ]
    ]
    .corr()
    .iloc[0, 1]
)

print(
    f"\nBattery Capacity vs City Range "
    f"Correlation: "
    f"{battery_range_correlation:.3f}"
)


# =========================================================
# 6. PERFORMANCE INSIGHTS
# =========================================================

print_section("6. PERFORMANCE INSIGHTS")

highest_speed = df.loc[
    df["Top Speed kmph"].idxmax()
]

print("Highest Top Speed Vehicle:")

print(
    highest_speed[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Top Speed kmph",
            "Price",
            "Battery Capacity kWh"
        ]
    ]
)

highest_motor_power = df.loc[
    df["Motor Power Kw"].idxmax()
]

print("\nHighest Motor Power Vehicle:")

print(
    highest_motor_power[
        [
            "Brand",
            "Model",
            "Vehicle Type",
            "Motor Power Kw",
            "Price"
        ]
    ]
)

torque_df = df.dropna(
    subset=["Torque Nm"]
)

if len(torque_df) > 0:

    highest_torque = torque_df.loc[
        torque_df["Torque Nm"].idxmax()
    ]

    print("\nHighest Torque Vehicle:")

    print(
        highest_torque[
            [
                "Brand",
                "Model",
                "Vehicle Type",
                "Torque Nm",
                "Price"
            ]
        ]
    )


# =========================================================
# 7. CHARGING INSIGHTS
# =========================================================

print_section("7. CHARGING INSIGHTS")

print("Charging Type Distribution:")

print(
    df["Charging Type"]
    .value_counts()
)

most_common_charging = (
    df["Charging Type"]
    .value_counts()
    .idxmax()
)

print(
    f"\nMost Common Charging Type: "
    f"{most_common_charging}"
)

charging_time_df = df.dropna(
    subset=["Charging Time 0 100 Hr"]
)

if len(charging_time_df) > 0:

    fastest_charging = charging_time_df.loc[
        charging_time_df[
            "Charging Time 0 100 Hr"
        ].idxmin()
    ]

    print(
        "\nFastest 0–100 Charging Vehicle:"
    )

    print(
        fastest_charging[
            [
                "Brand",
                "Model",
                "Vehicle Type",
                "Charging Time 0 100 Hr"
            ]
        ]
    )


# =========================================================
# 8. LAUNCH STATUS INSIGHTS
# =========================================================

print_section("8. LAUNCH STATUS INSIGHTS")

print(launch_status_counts)

available_count = launch_status_counts.get(
    "Available",
    0
)

upcoming_count = launch_status_counts.get(
    "Upcoming",
    0
)

concept_count = launch_status_counts.get(
    "Concept",
    0
)

print(
    f"\nAvailable Vehicles: "
    f"{available_count}"
)

print(
    f"Upcoming Vehicles: "
    f"{upcoming_count}"
)

print(
    f"Concept Vehicles: "
    f"{concept_count}"
)

print(
    f"Available Vehicle Percentage: "
    f"{available_count / total_vehicles * 100:.2f}%"
)


# =========================================================
# 9. DATA AVAILABILITY INSIGHTS
# =========================================================

print_section("9. DATA AVAILABILITY INSIGHTS")

availability_columns = [
    "Scooter Type",
    "Seat Height mm",
    "Charging Time 0 80 Min",
    "Fast Charging",
    "Torque Nm",
    "Variant",
    "Wheel Front Inch",
    "Wheel Rear Inch",
    "Kerb Weight kg",
    "Wheelbase mm",
    "Motor Type",
    "Ground Clearance mm",
    "Certified Range km",
    "Gradeability Percent"
]

availability_results = []

for column in availability_columns:

    if column in df_raw.columns:

        raw_column = (
            df_raw[column]
            .astype(str)
            .str.strip()
        )

        not_available = (
            raw_column
            .eq("Not Available")
            .sum()
        )

        available = (
            total_vehicles -
            not_available
        )

        availability_percentage = (
            available /
            total_vehicles *
            100
        )

        availability_results.append(
            [
                column,
                available,
                not_available,
                round(
                    availability_percentage,
                    2
                )
            ]
        )

availability_df = pd.DataFrame(
    availability_results,
    columns=[
        "Specification",
        "Available",
        "Not Available",
        "Availability %"
    ]
)

availability_df = (
    availability_df
    .sort_values(
        "Availability %"
    )
)

print(
    availability_df.to_string(
        index=False
    )
)

lowest_availability = (
    availability_df.iloc[0]
)

print(
    f"\nLowest Availability Specification: "
    f"{lowest_availability['Specification']}"
)

print(
    f"Availability: "
    f"{lowest_availability['Availability %']:.2f}%"
)


# =========================================================
# 10. OUTLIER INSIGHTS
# =========================================================

print_section("10. OUTLIER INSIGHTS")


def find_iqr_outliers(column):

    data = df[column].dropna()

    if len(data) == 0:

        return pd.DataFrame()

    q1 = data.quantile(0.25)

    q3 = data.quantile(0.75)

    iqr = q3 - q1

    lower_bound = (
        q1 -
        1.5 * iqr
    )

    upper_bound = (
        q3 +
        1.5 * iqr
    )

    outliers = df[
        (df[column] < lower_bound)
        |
        (df[column] > upper_bound)
    ]

    return outliers


for column in [
    "Price",
    "Motor Power Kw",
    "Torque Nm"
]:

    outliers = find_iqr_outliers(
        column
    )

    print(
        f"\n{column} Outlier Count: "
        f"{len(outliers)}"
    )

    if len(outliers) > 0:

        display_columns = [
            "Brand",
            "Model",
            "Vehicle Type",
            column
        ]

        if column != "Price":

            display_columns.append(
                "Price"
            )

        output = (
            outliers[
                display_columns
            ]
            .sort_values(
                by=column,
                ascending=False
            )
            .head(5)
        )

        print(
            output.to_string(
                index=False
            )
        )


# =========================================================
# 11. CORRELATION INSIGHTS
# =========================================================

print_section("11. CORRELATION INSIGHTS")

correlation_columns = [
    "Price",
    "Battery Capacity kWh",
    "Top Speed kmph",
    "Range City km",
    "Range Highway km",
    "Motor Power Kw",
    "Torque Nm",
    "Charging Time 0 100 Hr"
]

correlation_df = (
    df[
        correlation_columns
    ]
    .corr()
)

print(
    correlation_df.round(3)
)

print(
    "\nImportant Correlations:"
)

correlation_pairs = [
    (
        "Battery Capacity kWh",
        "Range City km"
    ),
    (
        "Battery Capacity kWh",
        "Price"
    ),
    (
        "Price",
        "Top Speed kmph"
    ),
    (
        "Price",
        "Range City km"
    ),
    (
        "Motor Power Kw",
        "Top Speed kmph"
    )
]

for col1, col2 in correlation_pairs:

    value = correlation_df.loc[
        col1,
        col2
    ]

    print(
        f"{col1} vs {col2}: "
        f"{value:.3f}"
    )


# =========================================================
# 12. FINAL KEY TAKEAWAYS
# =========================================================

print_section("12. FINAL KEY TAKEAWAYS")

price_battery_correlation = (
    correlation_df.loc[
        "Battery Capacity kWh",
        "Price"
    ]
)

price_speed_correlation = (
    correlation_df.loc[
        "Price",
        "Top Speed kmph"
    ]
)

print(
    f"1. The dataset contains "
    f"{total_vehicles} electric vehicles "
    f"across {total_brands} brands."
)

print(
    f"2. {largest_vehicle_type} is the most "
    f"common vehicle type in the dataset."
)

print(
    f"3. {top_brand} has the highest number "
    f"of vehicles in the dataset."
)

print(
    f"4. Battery capacity and city range "
    f"have a strong positive correlation "
    f"({battery_range_correlation:.2f})."
)

print(
    f"5. Battery capacity and price have "
    f"a strong positive correlation "
    f"({price_battery_correlation:.2f})."
)

print(
    f"6. Price and top speed have a positive "
    f"relationship "
    f"({price_speed_correlation:.2f})."
)

print(
    f"7. {available_count} vehicles are "
    f"currently listed as Available."
)

print(
    f"8. The least available specification "
    f"is {lowest_availability['Specification']} "
    f"with {lowest_availability['Availability %']:.2f}% "
    f"availability."
)

print(
    "9. High-value outliers in price, "
    "motor power and torque mainly represent "
    "premium or high-performance EVs."
)

print(
    "10. Battery capacity, range, price and "
    "performance are important dimensions "
    "for comparing EVs."
)


# =========================================================
# COMPLETION MESSAGE
# =========================================================

print_section("INSIGHTS ANALYSIS COMPLETED")

print(
    "All key insight sections were generated successfully."
)