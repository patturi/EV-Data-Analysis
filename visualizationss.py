"""
# ============================================================
# VISUALIZATION 1: ELECTRIC VEHICLE DISTRIBUTION BY TYPE
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


# ============================================================
# 1. LOAD DATA
# ============================================================

df = pd.read_csv("data/firebase_clean.csv")

vehicle_counts = df["Vehicle Type"].value_counts()

vehicle_types = ["Car", "Scooter", "Bike"]

vehicle_counts = vehicle_counts.reindex(vehicle_types)

total_vehicles = vehicle_counts.sum()

vehicle_percentages = (
    vehicle_counts / total_vehicles * 100
)


# ============================================================
# 2. COLORS
# ============================================================

colors = {
    "Car": "#16C60C",
    "Scooter": "#087CF0",
    "Bike": "#D96B16"
}

bar_colors = [
    colors[vehicle_type]
    for vehicle_type in vehicle_types
]


# ============================================================
# 3. CREATE FIGURE
# ============================================================

fig = plt.figure(
    figsize=(14, 10),
    facecolor="white"
)


# ============================================================
# 4. MAIN TITLE
# ============================================================

fig.text(
    0.5,
    0.965,
    "Electric Vehicle Distribution by Type",
    ha="center",
    va="center",
    fontsize=22,
    fontweight="bold",
    color="#0B1F3A"
)


# ============================================================
# 5. SUBTITLE
#    Increased gap from main title
# ============================================================

fig.text(
    0.5,
    0.915,
    f"Overview of {total_vehicles} Electric Vehicles in the Dataset",
    ha="center",
    va="center",
    fontsize=13,
    color="#444444"
)


# ============================================================
# 6. SUMMARY CARDS
# ============================================================

most_common_type = vehicle_counts.idxmax()

average_share = vehicle_percentages.mean()

summary_items = [
    ("Total Vehicles", str(total_vehicles), "#16C60C"),
    ("Vehicle Types", str(len(vehicle_types)), "#087CF0"),
    ("Most Common Type", most_common_type, "#5146D8"),
    ("Avg. Share per Type", f"{average_share:.1f}%", "#D96B16")
]


box_positions = [
    (0.07, 0.795),
    (0.30, 0.795),
    (0.53, 0.795),
    (0.76, 0.795)
]


for (label, value, color), (x, y) in zip(
    summary_items,
    box_positions
):

    box = FancyBboxPatch(
        (x, y),
        0.19,
        0.075,
        boxstyle="round,pad=0.01,rounding_size=0.02",
        linewidth=1,
        edgecolor="#D9E2E8",
        facecolor="white",
        transform=fig.transFigure
    )

    fig.add_artist(box)

    fig.text(
        x + 0.095,
        y + 0.048,
        label,
        ha="center",
        va="center",
        fontsize=9,
        color="#555555"
    )

    fig.text(
        x + 0.095,
        y + 0.022,
        value,
        ha="center",
        va="center",
        fontsize=15,
        fontweight="bold",
        color=color
    )


# ============================================================
# 7. MAIN CHART
# ============================================================

ax = fig.add_axes(
    [0.10, 0.30, 0.82, 0.39]
)


bars = ax.bar(
    vehicle_types,
    vehicle_counts.values,
    color=bar_colors,
    width=0.55
)


# ============================================================
# 8. CHART TITLE
# ============================================================

ax.set_title(
    "Vehicle Type Distribution",
    fontsize=16,
    fontweight="bold",
    color="#0B1F3A",
    pad=20
)


# ============================================================
# 9. Y-AXIS
# ============================================================

ax.set_ylabel(
    "Number of Vehicles",
    fontsize=11,
    fontweight="bold"
)

ax.set_ylim(
    0,
    vehicle_counts.max() + 18
)


# ============================================================
# 10. GRID
# ============================================================

ax.grid(
    axis="y",
    linestyle="--",
    linewidth=0.8,
    alpha=0.20
)

ax.set_axisbelow(True)


# ============================================================
# 11. CLEAN SPINES
# ============================================================

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)


# ============================================================
# 12. REMOVE DEFAULT X-AXIS LABELS
# ============================================================

ax.set_xticks([])


# ============================================================
# 13. COUNT + PERCENTAGE ABOVE BARS
# ============================================================

for bar, vehicle_type in zip(
    bars,
    vehicle_types
):

    count = vehicle_counts[vehicle_type]

    percentage = vehicle_percentages[vehicle_type]

    x_position = (
        bar.get_x() +
        bar.get_width() / 2
    )


    # --------------------------------------------------------
    # COUNT
    # --------------------------------------------------------
    # Moved higher to create more space
    # --------------------------------------------------------

    ax.text(
        x_position,
        bar.get_height() + 5.5,
        f"{count}",
        ha="center",
        va="bottom",
        fontsize=19,
        fontweight="bold",
        color=colors[vehicle_type]
    )


    # --------------------------------------------------------
    # PERCENTAGE
    # --------------------------------------------------------
    # Positioned lower than count but still separated
    # --------------------------------------------------------

    ax.text(
        x_position,
        bar.get_height() + 2.0,
        f"({percentage:.1f}%)",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold",
        color="#222222"
    )


# ============================================================
# 14. VEHICLE ICONS
# ============================================================

vehicle_icons = {
    "Car": "🚗",
    "Scooter": "🛵",
    "Bike": "🏍"
}


for index, vehicle_type in enumerate(vehicle_types):

    ax.text(
        index,
        -0.085,
        vehicle_icons[vehicle_type],
        transform=ax.get_xaxis_transform(),
        ha="center",
        va="center",
        fontsize=20,
        fontname="Segoe UI Emoji"
    )


# ============================================================
# 15. PERCENTAGE BELOW ICON
#
# IMPORTANT:
# Vehicle names (Car/Scooter/Bike) have been removed.
# Only icon + percentage are displayed.
# ============================================================

for index, vehicle_type in enumerate(vehicle_types):

    percentage = vehicle_percentages[vehicle_type]

    ax.text(
        index,
        -0.165,
        f"●  {percentage:.1f}%",
        transform=ax.get_xaxis_transform(),
        ha="center",
        va="center",
        fontsize=10,
        fontweight="bold",
        color=colors[vehicle_type]
    )


# ============================================================
# 16. INSIGHT BOX
# ============================================================

insight = (
    f"{most_common_type}s dominate the EV landscape in this dataset, "
    f"representing {vehicle_percentages[most_common_type]:.1f}% "
    f"of all vehicles, followed by Scooters "
    f"({vehicle_percentages['Scooter']:.1f}%) and Bikes "
    f"({vehicle_percentages['Bike']:.1f}%)."
)


fig.text(
    0.5,
    0.105,
    insight,
    ha="center",
    va="center",
    fontsize=10.5,
    color="#263238",
    bbox=dict(
        boxstyle="round,pad=0.75",
        facecolor="#F8FFFA",
        edgecolor="#A8DDB5",
        linewidth=1.4
    )
)


# ============================================================
# 17. SAVE
# ============================================================

plt.savefig(
    "visualizations/vehicle_type_distribution.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)


# ============================================================
# 18. DISPLAY
# ============================================================

plt.show()
# ============================================================
# VISUALIZATION 2: VEHICLES BY BRAND
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


# ============================================================
# 1. LOAD DATA
# ============================================================

df = pd.read_csv("data/firebase_clean.csv")


# ============================================================
# 2. BRAND ANALYSIS
# ============================================================

brand_counts = (
    df["Brand"]
    .value_counts()
    .head(15)
)

total_vehicles = len(df)

brand_percentages = (
    brand_counts / total_vehicles * 100
)


# ============================================================
# 3. COLORS
# ============================================================

colors = [
    "#16C60C",
    "#087CF0",
    "#7B4DFF",
    "#FF8A00",
    "#00A6A6",
    "#E83E8C",
    "#6C757D",
    "#20C997",
    "#FFB000",
    "#795548",
    "#009688",
    "#3F51B5",
    "#9C27B0",
    "#607D8B",
    "#F4511E"
]


# ============================================================
# 4. CREATE FIGURE
# ============================================================

fig = plt.figure(
    figsize=(14, 10),
    facecolor="white"
)


# ============================================================
# 5. MAIN TITLE
# ============================================================

fig.text(
    0.5,
    0.965,
    "Electric Vehicle Distribution by Brand",
    ha="center",
    va="center",
    fontsize=22,
    fontweight="bold",
    color="#0B1F3A"
)


# ============================================================
# 6. SUBTITLE
# ============================================================

fig.text(
    0.5,
    0.915,
    f"Top 15 EV Brands in the Dataset | {total_vehicles} Total Vehicles",
    ha="center",
    va="center",
    fontsize=13,
    color="#444444"
)


# ============================================================
# 7. SUMMARY INFORMATION
# ============================================================

top_brand = brand_counts.idxmax()
top_brand_count = brand_counts.max()

number_of_brands = df["Brand"].nunique()

top_15_percentage = (
    brand_counts.sum() / total_vehicles * 100
)


summary_items = [
    (
        "Total Vehicles",
        str(total_vehicles),
        "#16C60C"
    ),
    (
        "Total Brands",
        str(number_of_brands),
        "#087CF0"
    ),
    (
        "Leading Brand",
        top_brand,
        "#7B4DFF"
    ),
    (
        "Top Brand Vehicles",
        str(top_brand_count),
        "#FF8A00"
    )
]


# ============================================================
# 8. SUMMARY CARDS
# ============================================================

box_positions = [
    (0.07, 0.795),
    (0.30, 0.795),
    (0.53, 0.795),
    (0.76, 0.795)
]


for (label, value, color), (x, y) in zip(
    summary_items,
    box_positions
):

    box = FancyBboxPatch(
        (x, y),
        0.19,
        0.075,
        boxstyle="round,pad=0.01,rounding_size=0.02",
        linewidth=1,
        edgecolor="#D9E2E8",
        facecolor="white",
        transform=fig.transFigure
    )

    fig.add_artist(box)

    fig.text(
        x + 0.095,
        y + 0.048,
        label,
        ha="center",
        va="center",
        fontsize=9,
        color="#555555"
    )

    fig.text(
        x + 0.095,
        y + 0.022,
        value,
        ha="center",
        va="center",
        fontsize=14,
        fontweight="bold",
        color=color
    )


# ============================================================
# 9. MAIN CHART
# ============================================================

ax = fig.add_axes(
    [0.16, 0.27, 0.72, 0.47]
)


# Reverse so highest brand appears at the top
brands = brand_counts.index[::-1]

counts = brand_counts.values[::-1]

percentages = brand_percentages.values[::-1]

bar_colors = colors[:len(brands)][::-1]


bars = ax.barh(
    brands,
    counts,
    color=bar_colors,
    height=0.62
)


# ============================================================
# 10. CHART TITLE
# ============================================================

ax.set_title(
    "Top 15 Brands by Number of Electric Vehicles",
    fontsize=16,
    fontweight="bold",
    color="#0B1F3A",
    pad=20
)


# ============================================================
# 11. X-AXIS
# ============================================================

ax.set_xlabel(
    "Number of Vehicles",
    fontsize=11,
    fontweight="bold"
)


# ============================================================
# 12. GRID
# ============================================================

ax.grid(
    axis="x",
    linestyle="--",
    linewidth=0.8,
    alpha=0.20
)

ax.set_axisbelow(True)


# ============================================================
# 13. CLEAN SPINES
# ============================================================

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)


# ============================================================
# 14. BAR LABELS
# ============================================================

for bar, count, percentage in zip(
    bars,
    counts,
    percentages
):

    y_position = (
        bar.get_y() +
        bar.get_height() / 2
    )

    ax.text(
        count + 0.25,
        y_position,
        f"{count}  ({percentage:.1f}%)",
        va="center",
        fontsize=10,
        fontweight="bold",
        color="#263238"
    )


# ============================================================
# 15. X-AXIS LIMIT
# ============================================================

ax.set_xlim(
    0,
    max(counts) + 5
)


# ============================================================
# 16. INSIGHT BOX
# ============================================================

insight = (
    f"{top_brand} has the highest representation in the dataset "
    f"with {top_brand_count} vehicles "
    f"({brand_percentages[top_brand]:.1f}% of all vehicles). "
    f"The top 15 brands together represent "
    f"{top_15_percentage:.1f}% of the dataset."
)


fig.text(
    0.5,
    0.105,
    insight,
    ha="center",
    va="center",
    fontsize=10.5,
    color="#263238",
    bbox=dict(
        boxstyle="round,pad=0.75",
        facecolor="#F8FFFA",
        edgecolor="#A8DDB5",
        linewidth=1.4
    )
)


# ============================================================
# 17. SAVE VISUALIZATION
# ============================================================

plt.savefig(
    "visualizations/vehicles_by_brand.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)


# ============================================================
# 18. DISPLAY
# ============================================================

plt.show()
# ============================================================
# VISUALIZATION 2: ELECTRIC VEHICLE DISTRIBUTION BY BRAND
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


# ============================================================
# 1. LOAD DATA
# ============================================================

df = pd.read_csv("data/firebase_clean.csv")


# ============================================================
# 2. BRAND ANALYSIS
# ============================================================

brand_counts = (
    df["Brand"]
    .value_counts()
    .head(15)
)

total_vehicles = len(df)

brand_percentages = (
    brand_counts / total_vehicles * 100
)


# ============================================================
# 3. SUMMARY VALUES
# ============================================================

top_brand = brand_counts.idxmax()

top_brand_count = brand_counts.max()

number_of_brands = df["Brand"].nunique()

top_15_percentage = (
    brand_counts.sum() / total_vehicles * 100
)


# ============================================================
# 4. COLORS
# ============================================================

colors = [
    "#16C60C",
    "#087CF0",
    "#7B4DFF",
    "#FF8A00",
    "#00A6A6",
    "#E83E8C",
    "#546E7A",
    "#20C997",
    "#FFB000",
    "#795548",
    "#009688",
    "#3F51B5",
    "#9C27B0",
    "#607D8B",
    "#F4511E"
]


# ============================================================
# 5. CREATE FIGURE
# ============================================================

fig = plt.figure(
    figsize=(14, 10),
    facecolor="white"
)


# ============================================================
# 6. MAIN TITLE
# ============================================================

fig.text(
    0.5,
    0.960,
    "Electric Vehicle Distribution by Brand",
    ha="center",
    va="center",
    fontsize=22,
    fontweight="bold",
    color="#0B1F3A"
)


# ============================================================
# 7. SUBTITLE
# ============================================================

fig.text(
    0.5,
    0.915,
    f"Top 15 EV Brands in the Dataset  |  {total_vehicles} Total Vehicles",
    ha="center",
    va="center",
    fontsize=12.5,
    color="#444444"
)


# ============================================================
# 8. SUMMARY CARDS
# ============================================================

summary_items = [
    (
        "Total Vehicles",
        str(total_vehicles),
        "#16C60C"
    ),
    (
        "Total Brands",
        str(number_of_brands),
        "#087CF0"
    ),
    (
        "Leading Brand",
        top_brand,
        "#5146D8"
    ),
    (
        "Top Brand Vehicles",
        str(top_brand_count),
        "#D96B16"
    )
]


# Card layout: Raised upward with clean internal padding and centering
box_positions = [
    (0.07, 0.815),
    (0.30, 0.815),
    (0.53, 0.815),
    (0.76, 0.815)
]


for (label, value, color), (x, y) in zip(
    summary_items,
    box_positions
):

    box = FancyBboxPatch(
        (x, y),
        0.17,
        0.065,
        boxstyle="round,pad=0.01,rounding_size=0.02",
        linewidth=1,
        edgecolor="#D9E2E8",
        facecolor="white",
        transform=fig.transFigure
    )

    fig.add_artist(box)


    # Card label

    fig.text(
        x + 0.085,
        y + 0.043,
        label,
        ha="center",
        va="center",
        fontsize=9,
        color="#555555"
    )


    # Card value

    fig.text(
        x + 0.085,
        y + 0.020,
        value,
        ha="center",
        va="center",
        fontsize=13.5,
        fontweight="bold",
        color=color
    )


# ============================================================
# 9. MAIN CHART AXES
# ============================================================

ax = fig.add_axes(
    [0.16, 0.22, 0.72, 0.47]
)


# ============================================================
# 10. PREPARE DATA
# ============================================================

brands = brand_counts.index[::-1]

counts = brand_counts.values[::-1]

percentages = brand_percentages.values[::-1]

bar_colors = colors[:len(brands)][::-1]


# ============================================================
# 11. HORIZONTAL BAR CHART
# ============================================================

bars = ax.barh(
    brands,
    counts,
    color=bar_colors,
    height=0.62
)


# ============================================================
# 12. CHART TITLE
# ============================================================

ax.set_title(
    "Top 15 Brands by Number of Electric Vehicles",
    fontsize=15,
    fontweight="bold",
    color="#0B1F3A",
    pad=14
)


# ============================================================
# 13. X-AXIS
# ============================================================

ax.set_xlabel(
    "Number of Vehicles",
    fontsize=11,
    fontweight="bold",
    color="#263238",
    labelpad=10
)


# ============================================================
# 14. GRID
# ============================================================

ax.grid(
    axis="x",
    linestyle="--",
    linewidth=0.8,
    alpha=0.20
)

ax.set_axisbelow(True)


# ============================================================
# 15. CLEAN SPINES
# ============================================================

ax.spines["top"].set_visible(False)

ax.spines["right"].set_visible(False)


# ============================================================
# 16. BAR LABELS
# ============================================================

for bar, count, percentage in zip(
    bars,
    counts,
    percentages
):

    y_position = (
        bar.get_y() +
        bar.get_height() / 2
    )

    ax.text(
        count + 0.25,
        y_position,
        f"{count}  ({percentage:.1f}%)",
        va="center",
        fontsize=10,
        fontweight="bold",
        color="#263238"
    )


# ============================================================
# 17. X-AXIS LIMIT
# ============================================================

ax.set_xlim(
    0,
    max(counts) + 5
)


# ============================================================
# 18. TICK PARAMETERS
# ============================================================

ax.tick_params(
    axis="y",
    labelsize=10
)

ax.tick_params(
    axis="x",
    labelsize=9
)


# ============================================================
# 19. INSIGHT BOX
# ============================================================

insight = (
    f"{top_brand} has the highest representation in the dataset "
    f"with {top_brand_count} vehicles "
    f"({brand_percentages[top_brand]:.1f}% of all vehicles). "
    f"The top 15 brands together represent "
    f"{top_15_percentage:.1f}% of the dataset."
)


fig.text(
    0.5,
    0.070,
    insight,
    ha="center",
    va="center",
    fontsize=10.5,
    color="#263238",
    bbox=dict(
        boxstyle="round,pad=0.75",
        facecolor="#F8FFFA",
        edgecolor="#A8DDB5",
        linewidth=1.4
    )
)


# ============================================================
# 20. SAVE VISUALIZATION
# ============================================================

plt.savefig(
    "visualizations/vehicles_by_brand.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)


# ============================================================
# 21. DISPLAY
# ============================================================

plt.show()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FuncFormatter

# ---------------------------------------------------------
# 1. LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Convert Price to numeric
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Remove missing values
price_df = df.dropna(subset=["Price", "Vehicle Type"]).copy()

# Vehicle types
vehicle_types = ["Car", "Scooter", "Bike"]

price_df = price_df[
    price_df["Vehicle Type"].isin(vehicle_types)
]

# ---------------------------------------------------------
# 2. CALCULATE SUMMARY
# ---------------------------------------------------------

total_vehicles = len(price_df)
total_types = price_df["Vehicle Type"].nunique()

avg_price = price_df["Price"].mean()

most_expensive_type = (
    price_df.groupby("Vehicle Type")["Price"]
    .mean()
    .idxmax()
)

avg_prices = (
    price_df.groupby("Vehicle Type")["Price"]
    .mean()
    .reindex(vehicle_types)
)

counts = (
    price_df["Vehicle Type"]
    .value_counts()
    .reindex(vehicle_types)
    .fillna(0)
)

# ---------------------------------------------------------
# 3. CREATE FIGURE
# ---------------------------------------------------------

fig = plt.figure(figsize=(14, 10), facecolor="white")

# ---------------------------------------------------------
# 4. MAIN TITLE & SUBTITLE
# ---------------------------------------------------------

fig.text(
    0.5,
    0.960,
    "Electric Vehicle Price Distribution by Type",
    ha="center",
    va="center",
    fontsize=22,
    fontweight="bold",
    color="#0B1F3A"
)

fig.text(
    0.5,
    0.915,
    f"Average EV Price Comparison Across {total_vehicles} Vehicles",
    ha="center",
    va="center",
    fontsize=12.5,
    color="#444444"
)

# ---------------------------------------------------------
# 5. SUMMARY CARDS
# ---------------------------------------------------------

cards = [
    ("Total Vehicles", f"{total_vehicles}", "#16A34A"),
    ("Vehicle Types", f"{total_types}", "#2563EB"),
    ("Average Price", f"₹{avg_price:,.0f}", "#7C3AED"),
    ("Highest Avg. Price", most_expensive_type, "#F97316")
]

card_positions = [
    (0.07, 0.815),
    (0.30, 0.815),
    (0.53, 0.815),
    (0.76, 0.815)
]

for (title, value, color), (x, y) in zip(cards, card_positions):

    box = FancyBboxPatch(
        (x, y),
        0.17,
        0.065,
        boxstyle="round,pad=0.01,rounding_size=0.02",
        linewidth=1,
        edgecolor="#D9E2E8",
        facecolor="white",
        transform=fig.transFigure
    )
    fig.add_artist(box)

    fig.text(
        x + 0.085,
        y + 0.043,
        title,
        ha="center",
        va="center",
        fontsize=9,
        color="#555555"
    )

    fig.text(
        x + 0.085,
        y + 0.020,
        value,
        ha="center",
        va="center",
        fontsize=13.5,
        fontweight="bold",
        color=color
    )

# ---------------------------------------------------------
# 6. MAIN CHART AXES
# ---------------------------------------------------------

ax = fig.add_axes([0.16, 0.22, 0.72, 0.47])

colors = ["#16A34A", "#2563EB", "#F97316"]

bars = ax.bar(
    vehicle_types,
    avg_prices.values,
    width=0.50,
    color=colors,
    edgecolor="white",
    linewidth=1.5
)

# ---------------------------------------------------------
# 7. VALUE LABELS ON BARS
# ---------------------------------------------------------

for bar, value in zip(bars, avg_prices.values):

    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + avg_prices.max() * 0.025,
        f"₹{value:,.0f}",
        ha="center",
        va="bottom",
        fontsize=12,
        fontweight="bold",
        color="#14213D"
    )

# ---------------------------------------------------------
# 8. AXIS LABELS & FORMATTING
# ---------------------------------------------------------

ax.set_title(
    "Average Price by Vehicle Type",
    fontsize=15,
    fontweight="bold",
    color="#0B1F3A",
    pad=14
)

ax.set_ylabel(
    "Average Price (₹)",
    fontsize=11,
    fontweight="bold",
    color="#263238"
)

ax.set_xlabel(
    "Vehicle Type",
    fontsize=11,
    fontweight="bold",
    color="#263238",
    labelpad=10
)

# Y-axis limit to leave room for value labels
ax.set_ylim(0, avg_prices.max() * 1.15)

# Format Y-axis in Lakhs
def lakh_formatter(x, pos):
    return f"₹{x/100000:.1f}L"

ax.yaxis.set_major_formatter(FuncFormatter(lakh_formatter))

# ---------------------------------------------------------
# 9. GRID & SPINES
# ---------------------------------------------------------

ax.grid(
    axis="y",
    linestyle="--",
    linewidth=0.8,
    alpha=0.20
)

ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Tick font sizes
ax.tick_params(axis="y", labelsize=10)
ax.tick_params(axis="x", labelsize=11)

# ---------------------------------------------------------
# 10. INSIGHT BOX
# ---------------------------------------------------------

highest_price = avg_prices.max()

insight = (
    f"{most_expensive_type}s have the highest average price "
    f"at ₹{highest_price:,.0f}. "
    f"This visualization highlights the large price difference "
    f"between vehicle categories."
)

fig.text(
    0.5,
    0.075,
    insight,
    ha="center",
    va="center",
    fontsize=10.5,
    color="#263238",
    bbox=dict(
        boxstyle="round,pad=0.75",
        facecolor="#F8FFFA",
        edgecolor="#A8DDB5",
        linewidth=1.4
    )
)

# ---------------------------------------------------------
# 11. FOOTER & SAVE
# ---------------------------------------------------------

fig.text(
    0.5,
    0.025,
    "Source: EV Dataset | Price analysis by vehicle category",
    ha="center",
    va="center",
    fontsize=9,
    color="#78909C"
)

plt.savefig(
    "visualizations/price_distribution_by_type.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# =========================================================
# 1. LOAD DATA
# =========================================================

df = pd.read_csv("data/firebase_clean.csv")

# Convert required columns to numeric
df["Battery Capacity kWh"] = pd.to_numeric(
    df["Battery Capacity kWh"],
    errors="coerce"
)

df["Range City km"] = pd.to_numeric(
    df["Range City km"],
    errors="coerce"
)

# Remove missing values
plot_df = df.dropna(
    subset=["Battery Capacity kWh", "Range City km"]
).copy()

# =========================================================
# 2. CORRELATION & SUMMARY VALUES
# =========================================================

correlation = plot_df[
    ["Battery Capacity kWh", "Range City km"]
].corr().iloc[0, 1]

total_vehicles = len(plot_df)

max_range_vehicle = plot_df.loc[
    plot_df["Range City km"].idxmax()
]

max_battery_vehicle = plot_df.loc[
    plot_df["Battery Capacity kWh"].idxmax()
]

# =========================================================
# 3. CREATE FIGURE
# =========================================================

fig = plt.figure(figsize=(14, 10), facecolor="white")

# =========================================================
# 4. MAIN TITLE & SUBTITLE
# =========================================================

fig.text(
    0.5,
    0.960,
    "Battery Capacity vs City Range",
    ha="center",
    va="center",
    fontsize=22,
    fontweight="bold",
    color="#0B1F3A"
)

fig.text(
    0.5,
    0.915,
    f"Relationship Between Battery Size & Real-World City Range  |  {total_vehicles} Vehicles",
    ha="center",
    va="center",
    fontsize=12.5,
    color="#444444"
)

# =========================================================
# 5. SUMMARY CARDS
# =========================================================

cards = [
    (
        "Vehicles Analysed",
        f"{total_vehicles}",
        "#16A34A"
    ),
    (
        "Correlation",
        f"{correlation:.2f}",
        "#2563EB"
    ),
    (
        "Highest City Range",
        f"{max_range_vehicle['Range City km']:.0f} km",
        "#7C3AED"
    ),
    (
        "Largest Battery",
        f"{max_battery_vehicle['Battery Capacity kWh']:.1f} kWh",
        "#F97316"
    )
]

card_positions = [
    (0.07, 0.815),
    (0.30, 0.815),
    (0.53, 0.815),
    (0.76, 0.815)
]

for (title, value, color), (x, y) in zip(cards, card_positions):

    box = FancyBboxPatch(
        (x, y),
        0.17,
        0.065,
        boxstyle="round,pad=0.01,rounding_size=0.02",
        linewidth=1,
        edgecolor="#D9E2E8",
        facecolor="white",
        transform=fig.transFigure
    )
    fig.add_artist(box)

    fig.text(
        x + 0.085,
        y + 0.043,
        title,
        ha="center",
        va="center",
        fontsize=9,
        color="#555555"
    )

    fig.text(
        x + 0.085,
        y + 0.020,
        value,
        ha="center",
        va="center",
        fontsize=13.5,
        fontweight="bold",
        color=color
    )

# =========================================================
# 6. MAIN CHART AXES
# =========================================================

ax = fig.add_axes(
    [0.16, 0.22, 0.72, 0.47]
)

# =========================================================
# 7. SCATTER PLOT
# =========================================================

scatter = ax.scatter(
    plot_df["Battery Capacity kWh"],
    plot_df["Range City km"],
    s=80,
    alpha=0.70,
    color="#2563EB",
    edgecolors="white",
    linewidth=1.0
)

# =========================================================
# 8. TREND LINE
# =========================================================

x_vals = plot_df["Battery Capacity kWh"]
y_vals = plot_df["Range City km"]

m, b = np.polyfit(x_vals, y_vals, 1)

x_line = np.linspace(
    x_vals.min(),
    x_vals.max(),
    100
)

y_line = m * x_line + b

ax.plot(
    x_line,
    y_line,
    linestyle="--",
    linewidth=2.2,
    color="#F97316",
    label=f"Trend Line (r = {correlation:.2f})"
)

# =========================================================
# 9. ANNOTATE TOP VEHICLES
# =========================================================

top_range = plot_df.nlargest(
    3,
    "Range City km"
)

for _, row in top_range.iterrows():

    ax.annotate(
        row["Model"],
        (
            row["Battery Capacity kWh"],
            row["Range City km"]
        ),
        xytext=(8, 6),
        textcoords="offset points",
        fontsize=9,
        fontweight="bold",
        color="#0B1F3A"
    )

# =========================================================
# 10. AXES TITLES & FORMATTING
# =========================================================

ax.set_title(
    "Battery Capacity and City Driving Range",
    fontsize=15,
    fontweight="bold",
    color="#0B1F3A",
    pad=14
)

ax.set_xlabel(
    "Battery Capacity (kWh)",
    fontsize=11,
    fontweight="bold",
    color="#263238",
    labelpad=10
)

ax.set_ylabel(
    "City Range (km)",
    fontsize=11,
    fontweight="bold",
    color="#263238",
    labelpad=10
)

# =========================================================
# 11. GRID, SPINES, LEGEND
# =========================================================

ax.grid(
    linestyle="--",
    linewidth=0.8,
    alpha=0.20
)

ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.tick_params(axis="y", labelsize=10)
ax.tick_params(axis="x", labelsize=10)

ax.legend(
    loc="upper left",
    frameon=True,
    facecolor="white",
    edgecolor="#D9E2E8",
    fontsize=10
)

# =========================================================
# 12. INSIGHT BOX
# =========================================================

fig.text(
    0.5,
    0.075,
    (
        f"Strong positive relationship: correlation = {correlation:.2f}. "
        f"Vehicles with larger battery capacities generally provide "
        f"higher city driving ranges."
    ),
    ha="center",
    va="center",
    fontsize=10.5,
    color="#263238",
    bbox=dict(
        boxstyle="round,pad=0.75",
        facecolor="#F8FFFA",
        edgecolor="#A8DDB5",
        linewidth=1.4
    )
)

# =========================================================
# 13. FOOTER & SAVE
# =========================================================

fig.text(
    0.5,
    0.025,
    "Source: EV Dataset | Battery and Range Analysis",
    ha="center",
    va="center",
    fontsize=9,
    color="#78909C"
)

plt.savefig(
    "visualizations/battery_vs_range_scatter.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()

# =========================================================
# VISUALIZATION 5
# CHARGING TIME BY VEHICLE TYPE
# =========================================================

# =========================================================
# VISUALIZATION 5
# CHARGING TIME BY VEHICLE TYPE
# =========================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# =========================================================
# 1. LOAD DATA
# =========================================================

df = pd.read_csv("data/firebase_clean.csv")

# Convert charging time to numeric
df["Charging Time 0 100 Hr"] = pd.to_numeric(
    df["Charging Time 0 100 Hr"],
    errors="coerce"
)

# Remove missing values
charging_df = df.dropna(
    subset=["Charging Time 0 100 Hr", "Vehicle Type"]
).copy()

# Keep only required vehicle types
vehicle_types = ["Car", "Scooter", "Bike"]

charging_df = charging_df[
    charging_df["Vehicle Type"].isin(vehicle_types)
]

# Vehicle icon mapping
vehicle_icons = {
    "Car": "🚗",
    "Scooter": "🛵",
    "Bike": "🏍️"
}

# =========================================================
# 2. CALCULATE AVERAGE CHARGING TIME & SUMMARY
# =========================================================

avg_charging = (
    charging_df
    .groupby("Vehicle Type")["Charging Time 0 100 Hr"]
    .mean()
    .reindex(vehicle_types)
)

total_vehicles = len(charging_df)

fastest_type = avg_charging.idxmin()
slowest_type = avg_charging.idxmax()

fastest_time = avg_charging.min()
slowest_time = avg_charging.max()

# =========================================================
# 3. CREATE FIGURE
# =========================================================

fig = plt.figure(figsize=(14, 10), facecolor="white")

# =========================================================
# 4. MAIN TITLE & SUBTITLE
# =========================================================

fig.text(
    0.5,
    0.960,
    "Electric Vehicle Charging Time by Type",
    ha="center",
    va="center",
    fontsize=22,
    fontweight="bold",
    color="#0B1F3A"
)

fig.text(
    0.5,
    0.915,
    f"Average 0–100% Charging Time Across {total_vehicles} Vehicles",
    ha="center",
    va="center",
    fontsize=12.5,
    color="#444444"
)

# =========================================================
# 5. SUMMARY CARDS
# =========================================================

cards = [
    (
        "Vehicles Analysed",
        f"{total_vehicles}",
        "#16A34A"
    ),
    (
        "Vehicle Types",
        "3",
        "#2563EB"
    ),
    (
        "Fastest Charging",
        f"{vehicle_icons[fastest_type]} {fastest_type}",
        "#7C3AED"
    ),
    (
        "Slowest Charging",
        f"{vehicle_icons[slowest_type]} {slowest_type}",
        "#F97316"
    )
]

card_positions = [
    (0.07, 0.815),
    (0.30, 0.815),
    (0.53, 0.815),
    (0.76, 0.815)
]

for (title, value, color), (x, y) in zip(cards, card_positions):

    box = FancyBboxPatch(
        (x, y),
        0.17,
        0.065,
        boxstyle="round,pad=0.01,rounding_size=0.02",
        linewidth=1,
        edgecolor="#D9E2E8",
        facecolor="white",
        transform=fig.transFigure
    )
    fig.add_artist(box)

    fig.text(
        x + 0.085,
        y + 0.043,
        title,
        ha="center",
        va="center",
        fontsize=9,
        color="#555555"
    )

    fig.text(
        x + 0.085,
        y + 0.020,
        value,
        ha="center",
        va="center",
        fontsize=13.5,
        fontweight="bold",
        color=color,
        fontfamily="Segoe UI Emoji"
    )

# =========================================================
# 6. BAR CHART
# =========================================================

ax = fig.add_axes(
    [0.16, 0.27, 0.72, 0.44]
)

colors = [
    "#16A34A",
    "#2563EB",
    "#F97316"
]

bars = ax.bar(
    vehicle_types,
    avg_charging.values,
    width=0.50,
    color=colors,
    edgecolor="white",
    linewidth=1.5
)

# =========================================================
# 7. VALUE LABELS ON BARS
# =========================================================

for bar, value in zip(bars, avg_charging.values):

    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + avg_charging.max() * 0.025,
        f"{value:.2f} hrs",
        ha="center",
        va="bottom",
        fontsize=12,
        fontweight="bold",
        color="#14213D"
    )

# =========================================================
# 8. AXES LABELS & FORMATTING
# =========================================================

ax.set_title(
    "Average Charging Time: 0–100%",
    fontsize=15,
    fontweight="bold",
    color="#0B1F3A",
    pad=14
)

# Set X-Axis Ticks with Vehicle Icons
icon_labels = [f"{vehicle_icons[vt]}\n{vt}" for vt in vehicle_types]
ax.set_xticks(range(len(vehicle_types)))
ax.set_xticklabels(
    icon_labels,
    fontsize=12,
    fontweight="bold",
    fontfamily="Segoe UI Emoji"
)

ax.set_xlabel(
    "Vehicle Type",
    fontsize=11,
    fontweight="bold",
    color="#263238",
    labelpad=6
)

ax.set_ylabel(
    "Charging Time (Hours)",
    fontsize=11,
    fontweight="bold",
    color="#263238",
    labelpad=10
)

ax.set_ylim(0, avg_charging.max() * 1.15)

# =========================================================
# 9. GRID & SPINES
# =========================================================

ax.grid(
    axis="y",
    linestyle="--",
    linewidth=0.8,
    alpha=0.20
)

ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.tick_params(axis="y", labelsize=10)

# =========================================================
# 10. INSIGHT BOX
# =========================================================

insight = (
    f"{vehicle_icons[fastest_type]} {fastest_type}s have the lowest average charging time "
    f"at {fastest_time:.2f} hours, while {vehicle_icons[slowest_type]} {slowest_type}s "
    f"take the longest at {slowest_time:.2f} hours."
)

fig.text(
    0.5,
    0.085,
    insight,
    ha="center",
    va="center",
    fontsize=10.5,
    color="#263238",
    fontfamily="Segoe UI Emoji",
    bbox=dict(
        boxstyle="round,pad=0.75",
        facecolor="#F8FFFA",
        edgecolor="#A8DDB5",
        linewidth=1.4
    )
)

# =========================================================
# 11. FOOTER & SAVE
# =========================================================

fig.text(
    0.5,
    0.025,
    "Source: EV Dataset | Charging Time Analysis",
    ha="center",
    va="center",
    fontsize=9,
    color="#78909C"
)

plt.savefig(
    "visualizations/charging_time_by_type.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()

# =========================================================
# VISUALIZATION 6
# TOP SPEED BY VEHICLE TYPE
# =========================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# =========================================================
# 1. LOAD DATA
# =========================================================

df = pd.read_csv("data/firebase_clean.csv")

# Convert Top Speed to numeric
df["Top Speed kmph"] = pd.to_numeric(
    df["Top Speed kmph"],
    errors="coerce"
)

# Remove missing values
speed_df = df.dropna(
    subset=["Top Speed kmph", "Vehicle Type"]
).copy()

# Keep required vehicle types
vehicle_types = ["Car", "Scooter", "Bike"]

speed_df = speed_df[
    speed_df["Vehicle Type"].isin(vehicle_types)
]

# Vehicle icon mapping
vehicle_icons = {
    "Car": "🚗",
    "Scooter": "🛵",
    "Bike": "🏍️"
}

# =========================================================
# 2. CALCULATE STATISTICS & SUMMARY
# =========================================================

speed_summary = (
    speed_df
    .groupby("Vehicle Type")["Top Speed kmph"]
    .agg(["mean", "min", "max"])
    .reindex(vehicle_types)
)

total_vehicles = len(speed_df)
highest_avg_type = speed_summary["mean"].idxmax()
highest_avg_speed = speed_summary["mean"].max()
highest_speed = speed_summary["max"].max()
highest_speed_type = speed_summary["max"].idxmax()

# =========================================================
# 3. CREATE FIGURE
# =========================================================

fig = plt.figure(figsize=(14, 10), facecolor="white")

# =========================================================
# 4. MAIN TITLE & SUBTITLE
# =========================================================

fig.text(
    0.5,
    0.960,
    "Electric Vehicle Top Speed Analysis",
    ha="center",
    va="center",
    fontsize=22,
    fontweight="bold",
    color="#0B1F3A"
)

fig.text(
    0.5,
    0.915,
    f"Top Speed Comparison Across {total_vehicles} Electric Vehicles",
    ha="center",
    va="center",
    fontsize=12.5,
    color="#444444"
)

# =========================================================
# 5. SUMMARY CARDS
# =========================================================

cards = [
    (
        "Vehicles Analysed",
        f"{total_vehicles}",
        "#16A34A"
    ),
    (
        "Highest Avg. Speed",
        f"{vehicle_icons[highest_avg_type]} {highest_avg_type}",
        "#2563EB"
    ),
    (
        "Avg. Top Speed",
        f"{highest_avg_speed:.0f} km/h",
        "#7C3AED"
    ),
    (
        "Maximum Speed",
        f"{highest_speed:.0f} km/h",
        "#F97316"
    )
]

card_positions = [
    (0.07, 0.815),
    (0.30, 0.815),
    (0.53, 0.815),
    (0.76, 0.815)
]

for (title, value, color), (x, y) in zip(cards, card_positions):

    box = FancyBboxPatch(
        (x, y),
        0.17,
        0.065,
        boxstyle="round,pad=0.01,rounding_size=0.02",
        linewidth=1,
        edgecolor="#D9E2E8",
        facecolor="white",
        transform=fig.transFigure
    )
    fig.add_artist(box)

    fig.text(
        x + 0.085,
        y + 0.043,
        title,
        ha="center",
        va="center",
        fontsize=9,
        color="#555555"
    )

    fig.text(
        x + 0.085,
        y + 0.020,
        value,
        ha="center",
        va="center",
        fontsize=13.5,
        fontweight="bold",
        color=color,
        fontfamily="Segoe UI Emoji"
    )

# =========================================================
# 6. BAR CHART
# =========================================================

ax = fig.add_axes(
    [0.16, 0.27, 0.72, 0.44]
)

x_pos = range(len(vehicle_types))

colors = [
    "#16A34A",
    "#2563EB",
    "#F97316"
]

bars = ax.bar(
    x_pos,
    speed_summary["mean"],
    width=0.50,
    color=colors,
    edgecolor="white",
    linewidth=1.5,
    label="Average Top Speed"
)

# =========================================================
# 7. MIN-MAX RANGE OVERLAYS & LABELS
# =========================================================

for i, vehicle_type in enumerate(vehicle_types):

    minimum = speed_summary.loc[vehicle_type, "min"]
    maximum = speed_summary.loc[vehicle_type, "max"]
    average = speed_summary.loc[vehicle_type, "mean"]

    # Vertical range line
    ax.vlines(
        i,
        minimum,
        maximum,
        color="#14213D",
        linewidth=2.5,
        zorder=4
    )

    # Minimum point
    ax.scatter(
        i,
        minimum,
        color="#64748B",
        s=60,
        zorder=5,
        label="Minimum Speed" if i == 0 else ""
    )

    # Maximum point
    ax.scatter(
        i,
        maximum,
        color="#DC2626",
        s=70,
        zorder=5,
        label="Maximum Speed" if i == 0 else ""
    )

    # Average value label above bar
    ax.text(
        i,
        average + 6,
        f"{average:.0f} km/h",
        ha="center",
        va="bottom",
        fontsize=11.5,
        fontweight="bold",
        color="#14213D"
    )

    # Maximum value label next to top dot
    ax.text(
        i + 0.08,
        maximum,
        f"Max: {maximum:.0f}",
        ha="left",
        va="center",
        fontsize=9.5,
        color="#DC2626",
        fontweight="bold"
    )

# =========================================================
# 8. AXES LABELS & FORMATTING
# =========================================================

ax.set_title(
    "Average Top Speed with Minimum–Maximum Range",
    fontsize=15,
    fontweight="bold",
    color="#0B1F3A",
    pad=14
)

# Set X-Axis Ticks with Vehicle Icons
icon_labels = [f"{vehicle_icons[vt]}\n{vt}" for vt in vehicle_types]
ax.set_xticks(list(x_pos))
ax.set_xticklabels(
    icon_labels,
    fontsize=12,
    fontweight="bold",
    fontfamily="Segoe UI Emoji"
)

ax.set_xlabel(
    "Vehicle Type",
    fontsize=11,
    fontweight="bold",
    color="#263238",
    labelpad=6
)

ax.set_ylabel(
    "Top Speed (km/h)",
    fontsize=11,
    fontweight="bold",
    color="#263238",
    labelpad=10
)

ax.set_ylim(0, 310)

# =========================================================
# 9. GRID & LEGEND
# =========================================================

ax.grid(
    axis="y",
    linestyle="--",
    linewidth=0.8,
    alpha=0.20
)

ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.tick_params(axis="y", labelsize=10)

ax.legend(
    loc="upper right",
    frameon=True,
    fontsize=9.5,
    facecolor="#F8FAFC",
    edgecolor="#E2E8F0"
)

# =========================================================
# 10. INSIGHT BOX
# =========================================================

insight = (
    f"{vehicle_icons[highest_avg_type]} {highest_avg_type}s have the highest average top speed "
    f"at {highest_avg_speed:.0f} km/h. "
    f"The maximum recorded top speed is {highest_speed:.0f} km/h "
    f"among {vehicle_icons[highest_speed_type]} {highest_speed_type}s."
)

fig.text(
    0.5,
    0.085,
    insight,
    ha="center",
    va="center",
    fontsize=10.5,
    color="#263238",
    fontfamily="Segoe UI Emoji",
    bbox=dict(
        boxstyle="round,pad=0.75",
        facecolor="#F8FFFA",
        edgecolor="#A8DDB5",
        linewidth=1.4
    )
)

# =========================================================
# 11. FOOTER & SAVE
# =========================================================

fig.text(
    0.5,
    0.025,
    "Source: EV Dataset | Top Speed Analysis",
    ha="center",
    va="center",
    fontsize=9,
    color="#78909C"
)

plt.savefig(
    "visualizations/top_speed_by_type.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()
# =========================================================
# VISUALIZATION 7
# BATTERY CAPACITY BY VEHICLE TYPE
# =========================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# =========================================================
# 1. LOAD DATA
# =========================================================

df = pd.read_csv("data/firebase_clean.csv")

# Convert battery capacity to numeric
df["Battery Capacity kWh"] = pd.to_numeric(
    df["Battery Capacity kWh"],
    errors="coerce"
)

# Remove missing values
battery_df = df.dropna(
    subset=["Battery Capacity kWh", "Vehicle Type"]
).copy()

# Keep required vehicle types
vehicle_types = ["Car", "Scooter", "Bike"]

battery_df = battery_df[
    battery_df["Vehicle Type"].isin(vehicle_types)
]

# Vehicle icon mapping
vehicle_icons = {
    "Car": "🚗",
    "Scooter": "🛵",
    "Bike": "🏍️"
}

# =========================================================
# 2. BATTERY STATISTICS & SUMMARY
# =========================================================

battery_summary = (
    battery_df
    .groupby("Vehicle Type")["Battery Capacity kWh"]
    .agg(["mean", "min", "max"])
    .reindex(vehicle_types)
)

total_vehicles = len(battery_df)
highest_avg_type = battery_summary["mean"].idxmax()
highest_avg_capacity = battery_summary["mean"].max()
largest_battery = battery_summary["max"].max()
largest_battery_type = battery_summary["max"].idxmax()

# =========================================================
# 3. CREATE FIGURE
# =========================================================

fig = plt.figure(figsize=(14, 10), facecolor="white")

# =========================================================
# 4. MAIN TITLE & SUBTITLE
# =========================================================

fig.text(
    0.5,
    0.960,
    "Electric Vehicle Battery Capacity Analysis",
    ha="center",
    va="center",
    fontsize=22,
    fontweight="bold",
    color="#0B1F3A"
)

fig.text(
    0.5,
    0.915,
    f"Battery Capacity Comparison Across {total_vehicles} Electric Vehicles",
    ha="center",
    va="center",
    fontsize=12.5,
    color="#444444"
)

# =========================================================
# 5. SUMMARY CARDS
# =========================================================

cards = [
    (
        "Vehicles Analysed",
        f"{total_vehicles}",
        "#16A34A"
    ),
    (
        "Highest Avg. Capacity",
        f"{vehicle_icons[highest_avg_type]} {highest_avg_type}",
        "#2563EB"
    ),
    (
        "Avg. Capacity",
        f"{highest_avg_capacity:.1f} kWh",
        "#7C3AED"
    ),
    (
        "Largest Battery",
        f"{largest_battery:.1f} kWh",
        "#F97316"
    )
]

card_positions = [
    (0.07, 0.805),
    (0.30, 0.805),
    (0.53, 0.805),
    (0.76, 0.805)
]

for (title, value, color), (x, y) in zip(cards, card_positions):

    box = FancyBboxPatch(
        (x, y),
        0.17,
        0.078,
        boxstyle="round,pad=0.01,rounding_size=0.02",
        linewidth=1,
        edgecolor="#D9E2E8",
        facecolor="white",
        transform=fig.transFigure
    )
    fig.add_artist(box)

    fig.text(
        x + 0.085,
        y + 0.052,
        title,
        ha="center",
        va="center",
        fontsize=9,
        color="#555555"
    )

    fig.text(
        x + 0.085,
        y + 0.022,
        value,
        ha="center",
        va="center",
        fontsize=13.5,
        fontweight="bold",
        color=color,
        fontfamily="Segoe UI Emoji"
    )

# =========================================================
# 6. MAIN CHART
# =========================================================

ax = fig.add_axes(
    [0.16, 0.27, 0.72, 0.44]
)

x_pos = np.arange(len(vehicle_types))

colors = [
    "#16A34A",
    "#2563EB",
    "#F97316"
]

# Bar width & offset
bar_width = 0.28
bar_x = x_pos - 0.08
line_x = x_pos + 0.12

bars = ax.bar(
    bar_x,
    battery_summary["mean"],
    width=bar_width,
    color=colors,
    edgecolor="white",
    linewidth=1.5,
    label="Average Capacity"
)

# =========================================================
# 7. MIN-MAX RANGE OVERLAYS & LABELS
# =========================================================

for i, vehicle_type in enumerate(vehicle_types):

    minimum = battery_summary.loc[vehicle_type, "min"]
    maximum = battery_summary.loc[vehicle_type, "max"]
    average = battery_summary.loc[vehicle_type, "mean"]

    bx = bar_x[i]
    lx = line_x[i]

    # Average label centered above bar
    ax.text(
        bx,
        average + (largest_battery * 0.025),
        f"{average:.1f} kWh",
        ha="center",
        va="bottom",
        fontsize=11,
        fontweight="bold",
        color="#14213D"
    )

    # Range whisker line (offset to the right)
    ax.vlines(
        lx,
        minimum,
        maximum,
        color="#14213D",
        linewidth=2.0,
        zorder=4
    )

    # Minimum marker
    ax.scatter(
        lx,
        minimum,
        color="#64748B",
        s=50,
        zorder=5,
        label="Minimum Capacity" if i == 0 else ""
    )

    # Maximum marker
    ax.scatter(
        lx,
        maximum,
        color="#DC2626",
        s=60,
        zorder=5,
        label="Maximum Capacity" if i == 0 else ""
    )

    # Maximum label next to top dot
    ax.text(
        lx + 0.05,
        maximum,
        f"Max: {maximum:.1f}",
        ha="left",
        va="center",
        fontsize=9.5,
        fontweight="bold",
        color="#DC2626"
    )

# =========================================================
# 8. AXES LABELS & FORMATTING
# =========================================================

ax.set_title(
    "Average Battery Capacity with Minimum–Maximum Range",
    fontsize=15,
    fontweight="bold",
    color="#0B1F3A",
    pad=14
)

# Set X-Axis Ticks with Vehicle Icons
icon_labels = [f"{vehicle_icons[vt]}\n{vt}" for vt in vehicle_types]
ax.set_xticks(list(x_pos))
ax.set_xticklabels(
    icon_labels,
    fontsize=12,
    fontweight="bold",
    fontfamily="Segoe UI Emoji"
)

ax.set_xlabel(
    "Vehicle Type",
    fontsize=11,
    fontweight="bold",
    color="#263238",
    labelpad=6
)

ax.set_ylabel(
    "Battery Capacity (kWh)",
    fontsize=11,
    fontweight="bold",
    color="#263238",
    labelpad=10
)

ax.set_ylim(0, largest_battery * 1.18)

# =========================================================
# 9. GRID & LEGEND
# =========================================================

ax.grid(
    axis="y",
    linestyle="--",
    linewidth=0.8,
    alpha=0.20
)

ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.tick_params(axis="y", labelsize=10)

ax.legend(
    loc="upper right",
    frameon=True,
    fontsize=9.5,
    facecolor="#F8FAFC",
    edgecolor="#E2E8F0"
)

# =========================================================
# 10. INSIGHT BOX
# =========================================================

insight = (
    f"{vehicle_icons[highest_avg_type]} {highest_avg_type}s have the highest average battery capacity "
    f"at {highest_avg_capacity:.1f} kWh. "
    f"The largest battery in the dataset is {largest_battery:.1f} kWh "
    f"among {vehicle_icons[largest_battery_type]} {largest_battery_type}s."
)

fig.text(
    0.5,
    0.085,
    insight,
    ha="center",
    va="center",
    fontsize=10.5,
    color="#263238",
    fontfamily="Segoe UI Emoji",
    bbox=dict(
        boxstyle="round,pad=0.75",
        facecolor="#F8FFFA",
        edgecolor="#A8DDB5",
        linewidth=1.4
    )
)

# =========================================================
# 11. FOOTER & SAVE
# =========================================================

fig.text(
    0.5,
    0.025,
    "Source: EV Dataset | Battery Capacity Analysis",
    ha="center",
    va="center",
    fontsize=9,
    color="#78909C"
)

plt.savefig(
    "visualizations/battery_capacity_by_type.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()
# =========================================================
# VISUALIZATION 8
# CITY RANGE BY VEHICLE TYPE
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/firebase_clean.csv")

# Convert range to numeric
df["Range City km"] = pd.to_numeric(
    df["Range City km"],
    errors="coerce"
)

# Remove missing values
range_df = df.dropna(
    subset=["Range City km", "Vehicle Type"]
)

# Vehicle types
vehicle_types = ["Car", "Scooter", "Bike"]

# Calculate average city range
avg_range = (
    range_df
    .groupby("Vehicle Type")["Range City km"]
    .mean()
    .reindex(vehicle_types)
)

# =========================================================
# CREATE CHART
# =========================================================

plt.figure(figsize=(10, 6))

bars = plt.bar(
    vehicle_types,
    avg_range.values
)

# Add values above bars
for bar, value in zip(
    bars,
    avg_range.values
):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 5,
        f"{value:.0f} km",
        ha="center",
        fontsize=11,
        fontweight="bold"
    )

# Title
plt.title(
    "Average City Range by Vehicle Type",
    fontsize=16,
    fontweight="bold"
)

# Axis labels
plt.xlabel(
    "Vehicle Type",
    fontsize=11
)

plt.ylabel(
    "Average City Range (km)",
    fontsize=11
)

# Grid
plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.3
)

# Remove top and right borders
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)

# Adjust layout
plt.tight_layout()

# Save
plt.savefig(
    "visualizations/city_range_by_vehicle_type.png",
    dpi=300,
    bbox_inches="tight"
)

# Display
plt.show()
# =========================================================
# VISUALIZATION 9
# CITY RANGE vs BATTERY CAPACITY
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Convert columns to numeric
df["Battery Capacity kWh"] = pd.to_numeric(
    df["Battery Capacity kWh"],
    errors="coerce"
)

df["Range City km"] = pd.to_numeric(
    df["Range City km"],
    errors="coerce"
)

# Remove missing values
plot_df = df.dropna(
    subset=[
        "Battery Capacity kWh",
        "Range City km",
        "Vehicle Type"
    ]
)

# ---------------------------------------------------------
# CREATE FIGURE
# ---------------------------------------------------------

plt.figure(
    figsize=(11, 7)
)

# ---------------------------------------------------------
# COLORS
# ---------------------------------------------------------

colors = {
    "Car": "#2563EB",
    "Scooter": "#16A34A",
    "Bike": "#F97316"
}

# ---------------------------------------------------------
# PLOT EACH VEHICLE TYPE
# ---------------------------------------------------------

for vehicle_type in ["Car", "Scooter", "Bike"]:

    data = plot_df[
        plot_df["Vehicle Type"] == vehicle_type
    ]

    plt.scatter(
        data["Battery Capacity kWh"],
        data["Range City km"],
        label=vehicle_type,
        color=colors[vehicle_type],
        s=70,
        alpha=0.75,
        edgecolors="white",
        linewidth=0.8
    )

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

plt.title(
    "Battery Capacity vs City Range",
    fontsize=18,
    fontweight="bold",
    pad=15
)

# ---------------------------------------------------------
# AXIS LABELS
# ---------------------------------------------------------

plt.xlabel(
    "Battery Capacity (kWh)",
    fontsize=12,
    fontweight="bold"
)

plt.ylabel(
    "City Range (km)",
    fontsize=12,
    fontweight="bold"
)

# ---------------------------------------------------------
# GRID
# ---------------------------------------------------------

plt.grid(
    linestyle="--",
    alpha=0.25
)

# ---------------------------------------------------------
# LEGEND
# ---------------------------------------------------------

plt.legend(
    title="Vehicle Type",
    fontsize=10,
    title_fontsize=11
)

# ---------------------------------------------------------
# REMOVE TOP / RIGHT BORDER
# ---------------------------------------------------------

plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)

# ---------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------

plt.tight_layout()

# ---------------------------------------------------------
# SAVE
# ---------------------------------------------------------

plt.savefig(
    "visualizations/battery_vs_city_range_by_type.png",
    dpi=300,
    bbox_inches="tight"
)

# ---------------------------------------------------------
# DISPLAY
# ---------------------------------------------------------

plt.show()
# =========================================================
# VISUALIZATION 10
# LAUNCH STATUS DISTRIBUTION
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Count launch status
status_counts = (
    df["Launch Status"]
    .value_counts()
)

# Keep logical order
status_order = [
    "Available",
    "Upcoming",
    "Concept"
]

status_counts = (
    status_counts
    .reindex(status_order)
    .fillna(0)
)

# Calculate percentages
total_vehicles = status_counts.sum()

status_percentages = (
    status_counts / total_vehicles * 100
)

# ---------------------------------------------------------
# COLORS
# ---------------------------------------------------------

colors = [
    "#16A34A",   # Available
    "#2563EB",   # Upcoming
    "#F97316"    # Concept
]

# ---------------------------------------------------------
# CREATE FIGURE
# ---------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(10, 6)
)

# ---------------------------------------------------------
# BAR CHART
# ---------------------------------------------------------

bars = ax.bar(
    status_counts.index,
    status_counts.values,
    color=colors,
    width=0.55
)

# ---------------------------------------------------------
# VALUE + PERCENTAGE LABELS
# ---------------------------------------------------------

for bar, count, percentage in zip(
    bars,
    status_counts.values,
    status_percentages.values
):

    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 1.5,
        f"{int(count)}\n({percentage:.1f}%)",
        ha="center",
        va="bottom",
        fontsize=11,
        fontweight="bold"
    )

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

ax.set_title(
    "Electric Vehicle Launch Status",
    fontsize=18,
    fontweight="bold",
    pad=18
)

# ---------------------------------------------------------
# AXIS LABELS
# ---------------------------------------------------------

ax.set_xlabel(
    "Launch Status",
    fontsize=11,
    fontweight="bold"
)

ax.set_ylabel(
    "Number of Vehicles",
    fontsize=11,
    fontweight="bold"
)

# ---------------------------------------------------------
# GRID
# ---------------------------------------------------------

ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

# ---------------------------------------------------------
# REMOVE TOP / RIGHT BORDER
# ---------------------------------------------------------

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ---------------------------------------------------------
# Y-AXIS SPACE
# ---------------------------------------------------------

ax.set_ylim(
    0,
    status_counts.max() + 15
)

# ---------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------

plt.tight_layout()

# ---------------------------------------------------------
# SAVE
# ---------------------------------------------------------

plt.savefig(
    "visualizations/launch_status_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

# ---------------------------------------------------------
# DISPLAY
# ---------------------------------------------------------

plt.show()
# =========================================================
# VISUALIZATION 11
# CHARGING TYPE DISTRIBUTION
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Count charging types
charging_counts = (
    df["Charging Type"]
    .value_counts()
)

# Calculate percentages
total_vehicles = charging_counts.sum()

charging_percentages = (
    charging_counts / total_vehicles * 100
)

# ---------------------------------------------------------
# CREATE FIGURE
# ---------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(11, 6.5)
)

# ---------------------------------------------------------
# COLORS
# ---------------------------------------------------------

colors = [
    "#2563EB",
    "#16A34A",
    "#F97316",
    "#7C3AED"
]

# ---------------------------------------------------------
# BAR CHART
# ---------------------------------------------------------

bars = ax.bar(
    charging_counts.index,
    charging_counts.values,
    color=colors[:len(charging_counts)],
    width=0.58
)

# ---------------------------------------------------------
# VALUE + PERCENTAGE LABELS
# ---------------------------------------------------------

for bar, count, percentage in zip(
    bars,
    charging_counts.values,
    charging_percentages.values
):

    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 1.2,
        f"{int(count)}  ({percentage:.1f}%)",
        ha="center",
        va="bottom",
        fontsize=10.5,
        fontweight="bold"
    )

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

ax.set_title(
    "Electric Vehicle Charging Type Distribution",
    fontsize=18,
    fontweight="bold",
    pad=18
)

# ---------------------------------------------------------
# AXIS LABELS
# ---------------------------------------------------------

ax.set_xlabel(
    "Charging Type",
    fontsize=11,
    fontweight="bold"
)

ax.set_ylabel(
    "Number of Vehicles",
    fontsize=11,
    fontweight="bold"
)

# ---------------------------------------------------------
# ROTATE X LABELS
# ---------------------------------------------------------

plt.xticks(
    rotation=12,
    ha="right"
)

# ---------------------------------------------------------
# GRID
# ---------------------------------------------------------

ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

# ---------------------------------------------------------
# REMOVE TOP / RIGHT BORDER
# ---------------------------------------------------------

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ---------------------------------------------------------
# Y-AXIS SPACE
# ---------------------------------------------------------

ax.set_ylim(
    0,
    charging_counts.max() + 10
)

# ---------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------

plt.tight_layout()

# ---------------------------------------------------------
# SAVE
# ---------------------------------------------------------

plt.savefig(
    "visualizations/charging_type_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

# ---------------------------------------------------------
# DISPLAY
# ---------------------------------------------------------

plt.show()
# =========================================================
# VISUALIZATION 12
# DRIVE TYPE DISTRIBUTION
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Count drive types
drive_counts = (
    df["Drive Type"]
    .value_counts()
)

# Calculate percentages
total_vehicles = drive_counts.sum()

drive_percentages = (
    drive_counts / total_vehicles * 100
)

# ---------------------------------------------------------
# CREATE FIGURE
# ---------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(10, 6)
)

# ---------------------------------------------------------
# COLORS
# ---------------------------------------------------------

colors = [
    "#2563EB",
    "#16A34A",
    "#F97316",
    "#7C3AED",
    "#DC2626"
]

# ---------------------------------------------------------
# BAR CHART
# ---------------------------------------------------------

bars = ax.bar(
    drive_counts.index,
    drive_counts.values,
    color=colors[:len(drive_counts)],
    width=0.55
)

# ---------------------------------------------------------
# VALUE + PERCENTAGE LABELS
# ---------------------------------------------------------

for bar, count, percentage in zip(
    bars,
    drive_counts.values,
    drive_percentages.values
):

    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 1.2,
        f"{int(count)}  ({percentage:.1f}%)",
        ha="center",
        va="bottom",
        fontsize=10.5,
        fontweight="bold"
    )

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

ax.set_title(
    "Electric Vehicle Drive Type Distribution",
    fontsize=18,
    fontweight="bold",
    pad=18
)

# ---------------------------------------------------------
# AXIS LABELS
# ---------------------------------------------------------

ax.set_xlabel(
    "Drive Type",
    fontsize=11,
    fontweight="bold"
)

ax.set_ylabel(
    "Number of Vehicles",
    fontsize=11,
    fontweight="bold"
)

# ---------------------------------------------------------
# GRID
# ---------------------------------------------------------

ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

# ---------------------------------------------------------
# REMOVE TOP / RIGHT BORDER
# ---------------------------------------------------------

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ---------------------------------------------------------
# ADD SPACE FOR LABELS
# ---------------------------------------------------------

ax.set_ylim(
    0,
    drive_counts.max() + 10
)

# ---------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------

plt.tight_layout()

# ---------------------------------------------------------
# SAVE
# ---------------------------------------------------------

plt.savefig(
    "visualizations/drive_type_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

# ---------------------------------------------------------
# DISPLAY
# ---------------------------------------------------------

plt.show()
# =========================================================
# VISUALIZATION 13
# AVERAGE PRICE BY BRAND
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Convert price to numeric
df["Price"] = pd.to_numeric(
    df["Price"],
    errors="coerce"
)

# Remove missing values
price_df = df.dropna(
    subset=["Price", "Brand"]
)

# ---------------------------------------------------------
# CALCULATE AVERAGE PRICE BY BRAND
# ---------------------------------------------------------

brand_price = (
    price_df
    .groupby("Brand")["Price"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

# ---------------------------------------------------------
# CREATE FIGURE
# ---------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(11, 7)
)

# ---------------------------------------------------------
# BAR CHART
# ---------------------------------------------------------

bars = ax.barh(
    brand_price.index[::-1],
    brand_price.values[::-1],
    color="#2563EB"
)

# ---------------------------------------------------------
# VALUE LABELS
# ---------------------------------------------------------

for bar, value in zip(
    bars,
    brand_price.values[::-1]
):

    ax.text(
        bar.get_width() + brand_price.max() * 0.01,
        bar.get_y() + bar.get_height() / 2,
        f"₹{value / 100000:.1f} L",
        va="center",
        fontsize=10.5,
        fontweight="bold"
    )

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

ax.set_title(
    "Top 10 Brands by Average EV Price",
    fontsize=18,
    fontweight="bold",
    pad=15
)

# ---------------------------------------------------------
# AXIS LABELS
# ---------------------------------------------------------

ax.set_xlabel(
    "Average Price (₹)",
    fontsize=11,
    fontweight="bold"
)

ax.set_ylabel(
    "Brand",
    fontsize=11,
    fontweight="bold"
)

# ---------------------------------------------------------
# FORMAT X-AXIS
# ---------------------------------------------------------

ax.xaxis.set_major_formatter(
    lambda x, pos: f"₹{x / 100000:.0f}L"
)

# ---------------------------------------------------------
# GRID
# ---------------------------------------------------------

ax.grid(
    axis="x",
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

# ---------------------------------------------------------
# REMOVE TOP / RIGHT BORDER
# ---------------------------------------------------------

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ---------------------------------------------------------
# ADD SPACE FOR LABELS
# ---------------------------------------------------------

ax.set_xlim(
    0,
    brand_price.max() * 1.15
)

# ---------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------

plt.tight_layout()

# ---------------------------------------------------------
# SAVE
# ---------------------------------------------------------

plt.savefig(
    "visualizations/average_price_by_brand.png",
    dpi=300,
    bbox_inches="tight"
)

# ---------------------------------------------------------
# DISPLAY
# ---------------------------------------------------------

plt.show()
# =========================================================
# VISUALIZATION 13
# AVERAGE PRICE BY BRAND
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Convert price to numeric
df["Price"] = pd.to_numeric(
    df["Price"],
    errors="coerce"
)

# Remove missing values
price_df = df.dropna(
    subset=["Price", "Brand"]
)

# ---------------------------------------------------------
# CALCULATE AVERAGE PRICE BY BRAND
# ---------------------------------------------------------

brand_price = (
    price_df
    .groupby("Brand")["Price"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

# ---------------------------------------------------------
# CREATE FIGURE
# ---------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(11, 7)
)

# ---------------------------------------------------------
# BAR CHART
# ---------------------------------------------------------

bars = ax.barh(
    brand_price.index[::-1],
    brand_price.values[::-1],
    color="#2563EB"
)

# ---------------------------------------------------------
# VALUE LABELS
# ---------------------------------------------------------

for bar, value in zip(
    bars,
    brand_price.values[::-1]
):

    ax.text(
        bar.get_width() + brand_price.max() * 0.01,
        bar.get_y() + bar.get_height() / 2,
        f"₹{value / 100000:.1f} L",
        va="center",
        fontsize=10.5,
        fontweight="bold"
    )

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

ax.set_title(
    "Top 10 Brands by Average EV Price",
    fontsize=18,
    fontweight="bold",
    pad=15
)

# ---------------------------------------------------------
# AXIS LABELS
# ---------------------------------------------------------

ax.set_xlabel(
    "Average Price (₹)",
    fontsize=11,
    fontweight="bold"
)

ax.set_ylabel(
    "Brand",
    fontsize=11,
    fontweight="bold"
)

# ---------------------------------------------------------
# FORMAT X-AXIS
# ---------------------------------------------------------

ax.xaxis.set_major_formatter(
    lambda x, pos: f"₹{x / 100000:.0f}L"
)

# ---------------------------------------------------------
# GRID
# ---------------------------------------------------------

ax.grid(
    axis="x",
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

# ---------------------------------------------------------
# REMOVE TOP / RIGHT BORDER
# ---------------------------------------------------------

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ---------------------------------------------------------
# ADD SPACE FOR LABELS
# ---------------------------------------------------------

ax.set_xlim(
    0,
    brand_price.max() * 1.15
)

# ---------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------

plt.tight_layout()

# ---------------------------------------------------------
# SAVE
# ---------------------------------------------------------

plt.savefig(
    "visualizations/average_price_by_brand.png",
    dpi=300,
    bbox_inches="tight"
)

# ---------------------------------------------------------
# DISPLAY
# ---------------------------------------------------------

plt.show()
# =========================================================
# VISUALIZATION 14
# PRICE vs TOP SPEED
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Convert columns to numeric
df["Price"] = pd.to_numeric(
    df["Price"],
    errors="coerce"
)

df["Top Speed kmph"] = pd.to_numeric(
    df["Top Speed kmph"],
    errors="coerce"
)

# Remove missing values
plot_df = df.dropna(
    subset=[
        "Price",
        "Top Speed kmph",
        "Vehicle Type"
    ]
)

# ---------------------------------------------------------
# CREATE FIGURE
# ---------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(11, 7)
)

# ---------------------------------------------------------
# COLORS BY VEHICLE TYPE
# ---------------------------------------------------------

colors = {
    "Car": "#2563EB",
    "Scooter": "#16A34A",
    "Bike": "#F97316"
}

# ---------------------------------------------------------
# SCATTER PLOT
# ---------------------------------------------------------

for vehicle_type in ["Car", "Scooter", "Bike"]:

    data = plot_df[
        plot_df["Vehicle Type"] == vehicle_type
    ]

    ax.scatter(
        data["Top Speed kmph"],
        data["Price"],
        color=colors[vehicle_type],
        label=vehicle_type,
        s=65,
        alpha=0.75,
        edgecolors="white",
        linewidth=0.8
    )

# ---------------------------------------------------------
# TREND LINE
# ---------------------------------------------------------

x = plot_df["Top Speed kmph"]
y = plot_df["Price"]

m, b = __import__("numpy").polyfit(
    x,
    y,
    1
)

x_line = __import__("numpy").linspace(
    x.min(),
    x.max(),
    100
)

y_line = m * x_line + b

ax.plot(
    x_line,
    y_line,
    linestyle="--",
    linewidth=2,
    color="#475569",
    label="Trend Line"
)

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

ax.set_title(
    "Price vs Top Speed of Electric Vehicles",
    fontsize=18,
    fontweight="bold",
    pad=15
)

# ---------------------------------------------------------
# AXIS LABELS
# ---------------------------------------------------------

ax.set_xlabel(
    "Top Speed (km/h)",
    fontsize=11,
    fontweight="bold"
)

ax.set_ylabel(
    "Price (₹)",
    fontsize=11,
    fontweight="bold"
)

# ---------------------------------------------------------
# FORMAT PRICE AXIS
# ---------------------------------------------------------

ax.yaxis.set_major_formatter(
    lambda x, pos: f"₹{x / 100000:.0f}L"
)

# ---------------------------------------------------------
# GRID
# ---------------------------------------------------------

ax.grid(
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

# ---------------------------------------------------------
# LEGEND
# ---------------------------------------------------------

ax.legend(
    title="Vehicle Type",
    fontsize=10,
    title_fontsize=11
)

# ---------------------------------------------------------
# REMOVE TOP / RIGHT BORDER
# ---------------------------------------------------------

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ---------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------

plt.tight_layout()

# ---------------------------------------------------------
# SAVE
# ---------------------------------------------------------

plt.savefig(
    "visualizations/price_vs_top_speed.png",
    dpi=300,
    bbox_inches="tight"
)

# ---------------------------------------------------------
# DISPLAY
# ---------------------------------------------------------

plt.show()
# =========================================================
# VISUALIZATION 15
# PRICE vs BATTERY CAPACITY
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Convert columns to numeric
df["Price"] = pd.to_numeric(
    df["Price"],
    errors="coerce"
)

df["Battery Capacity kWh"] = pd.to_numeric(
    df["Battery Capacity kWh"],
    errors="coerce"
)

# Remove missing values
plot_df = df.dropna(
    subset=[
        "Price",
        "Battery Capacity kWh",
        "Vehicle Type"
    ]
)

# ---------------------------------------------------------
# CREATE FIGURE
# ---------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(11, 7)
)

# ---------------------------------------------------------
# COLORS
# ---------------------------------------------------------

colors = {
    "Car": "#2563EB",
    "Scooter": "#16A34A",
    "Bike": "#F97316"
}

# ---------------------------------------------------------
# SCATTER PLOT
# ---------------------------------------------------------

for vehicle_type in ["Car", "Scooter", "Bike"]:

    data = plot_df[
        plot_df["Vehicle Type"] == vehicle_type
    ]

    ax.scatter(
        data["Battery Capacity kWh"],
        data["Price"],
        color=colors[vehicle_type],
        label=vehicle_type,
        s=65,
        alpha=0.75,
        edgecolors="white",
        linewidth=0.8
    )

# ---------------------------------------------------------
# TREND LINE
# ---------------------------------------------------------

x = plot_df["Battery Capacity kWh"]
y = plot_df["Price"]

m, b = np.polyfit(
    x,
    y,
    1
)

x_line = np.linspace(
    x.min(),
    x.max(),
    100
)

y_line = m * x_line + b

ax.plot(
    x_line,
    y_line,
    linestyle="--",
    linewidth=2,
    color="#475569",
    label="Trend Line"
)

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

ax.set_title(
    "Price vs Battery Capacity of Electric Vehicles",
    fontsize=18,
    fontweight="bold",
    pad=15
)

# ---------------------------------------------------------
# AXIS LABELS
# ---------------------------------------------------------

ax.set_xlabel(
    "Battery Capacity (kWh)",
    fontsize=11,
    fontweight="bold"
)

ax.set_ylabel(
    "Price (₹)",
    fontsize=11,
    fontweight="bold"
)

# ---------------------------------------------------------
# PRICE FORMAT
# ---------------------------------------------------------

ax.yaxis.set_major_formatter(
    lambda x, pos: f"₹{x / 100000:.0f}L"
)

# ---------------------------------------------------------
# GRID
# ---------------------------------------------------------

ax.grid(
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

# ---------------------------------------------------------
# LEGEND
# ---------------------------------------------------------

ax.legend(
    title="Vehicle Type",
    fontsize=10,
    title_fontsize=11
)

# ---------------------------------------------------------
# REMOVE TOP / RIGHT BORDER
# ---------------------------------------------------------

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ---------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------

plt.tight_layout()

# ---------------------------------------------------------
# SAVE
# ---------------------------------------------------------

plt.savefig(
    "visualizations/price_vs_battery_capacity.png",
    dpi=300,
    bbox_inches="tight"
)

# ---------------------------------------------------------
# DISPLAY
# ---------------------------------------------------------

plt.show()
# =========================================================
# VISUALIZATION 16
# CITY RANGE vs HIGHWAY RANGE
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Convert columns to numeric
df["Range City km"] = pd.to_numeric(
    df["Range City km"],
    errors="coerce"
)

df["Range Highway km"] = pd.to_numeric(
    df["Range Highway km"],
    errors="coerce"
)

# Remove missing values
plot_df = df.dropna(
    subset=[
        "Range City km",
        "Range Highway km",
        "Vehicle Type"
    ]
)

# ---------------------------------------------------------
# CREATE FIGURE
# ---------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(11, 7)
)

# ---------------------------------------------------------
# COLORS
# ---------------------------------------------------------

colors = {
    "Car": "#2563EB",
    "Scooter": "#16A34A",
    "Bike": "#F97316"
}

# ---------------------------------------------------------
# SCATTER PLOT
# ---------------------------------------------------------

for vehicle_type in ["Car", "Scooter", "Bike"]:

    data = plot_df[
        plot_df["Vehicle Type"] == vehicle_type
    ]

    ax.scatter(
        data["Range City km"],
        data["Range Highway km"],
        color=colors[vehicle_type],
        label=vehicle_type,
        s=65,
        alpha=0.75,
        edgecolors="white",
        linewidth=0.8
    )

# ---------------------------------------------------------
# REFERENCE LINE
# ---------------------------------------------------------

max_range = max(
    plot_df["Range City km"].max(),
    plot_df["Range Highway km"].max()
)

ax.plot(
    [0, max_range],
    [0, max_range],
    linestyle="--",
    linewidth=2,
    color="#64748B",
    label="City = Highway"
)

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

ax.set_title(
    "City Range vs Highway Range",
    fontsize=18,
    fontweight="bold",
    pad=15
)

# ---------------------------------------------------------
# AXIS LABELS
# ---------------------------------------------------------

ax.set_xlabel(
    "City Range (km)",
    fontsize=11,
    fontweight="bold"
)

ax.set_ylabel(
    "Highway Range (km)",
    fontsize=11,
    fontweight="bold"
)

# ---------------------------------------------------------
# GRID
# ---------------------------------------------------------

ax.grid(
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

# ---------------------------------------------------------
# LEGEND
# ---------------------------------------------------------

ax.legend(
    title="Vehicle Type",
    fontsize=10,
    title_fontsize=11
)

# ---------------------------------------------------------
# REMOVE TOP / RIGHT BORDER
# ---------------------------------------------------------

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ---------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------

plt.tight_layout()

# ---------------------------------------------------------
# SAVE
# ---------------------------------------------------------

plt.savefig(
    "visualizations/city_range_vs_highway_range.png",
    dpi=300,
    bbox_inches="tight"
)

# ---------------------------------------------------------
# DISPLAY
# ---------------------------------------------------------

plt.show()
# =========================================================
# VISUALIZATION 17
# MOTOR POWER vs TOP SPEED
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Convert columns to numeric
df["Motor Power Kw"] = pd.to_numeric(
    df["Motor Power Kw"],
    errors="coerce"
)

df["Top Speed kmph"] = pd.to_numeric(
    df["Top Speed kmph"],
    errors="coerce"
)

# Remove missing values
plot_df = df.dropna(
    subset=[
        "Motor Power Kw",
        "Top Speed kmph",
        "Vehicle Type"
    ]
)

# ---------------------------------------------------------
# CREATE FIGURE
# ---------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(11, 7)
)

# ---------------------------------------------------------
# COLORS
# ---------------------------------------------------------

colors = {
    "Car": "#2563EB",
    "Scooter": "#16A34A",
    "Bike": "#F97316"
}

# ---------------------------------------------------------
# SCATTER PLOT
# ---------------------------------------------------------

for vehicle_type in ["Car", "Scooter", "Bike"]:

    data = plot_df[
        plot_df["Vehicle Type"] == vehicle_type
    ]

    ax.scatter(
        data["Motor Power Kw"],
        data["Top Speed kmph"],
        color=colors[vehicle_type],
        label=vehicle_type,
        s=65,
        alpha=0.75,
        edgecolors="white",
        linewidth=0.8
    )

# ---------------------------------------------------------
# TREND LINE
# ---------------------------------------------------------

x = plot_df["Motor Power Kw"]
y = plot_df["Top Speed kmph"]

m, b = np.polyfit(
    x,
    y,
    1
)

x_line = np.linspace(
    x.min(),
    x.max(),
    100
)

y_line = m * x_line + b

ax.plot(
    x_line,
    y_line,
    linestyle="--",
    linewidth=2,
    color="#475569",
    label="Trend Line"
)

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

ax.set_title(
    "Motor Power vs Top Speed",
    fontsize=18,
    fontweight="bold",
    pad=15
)

# ---------------------------------------------------------
# AXIS LABELS
# ---------------------------------------------------------

ax.set_xlabel(
    "Motor Power (kW)",
    fontsize=11,
    fontweight="bold"
)

ax.set_ylabel(
    "Top Speed (km/h)",
    fontsize=11,
    fontweight="bold"
)

# ---------------------------------------------------------
# GRID
# ---------------------------------------------------------

ax.grid(
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

# ---------------------------------------------------------
# LEGEND
# ---------------------------------------------------------

ax.legend(
    title="Vehicle Type",
    fontsize=10,
    title_fontsize=11
)

# ---------------------------------------------------------
# REMOVE TOP / RIGHT BORDER
# ---------------------------------------------------------

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ---------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------

plt.tight_layout()

# ---------------------------------------------------------
# SAVE
# ---------------------------------------------------------

plt.savefig(
    "visualizations/motor_power_vs_top_speed.png",
    dpi=300,
    bbox_inches="tight"
)

# ---------------------------------------------------------
# DISPLAY
# ---------------------------------------------------------

plt.show()
# =========================================================
# VISUALIZATION 18
# BATTERY TYPE DISTRIBUTION
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Count battery types
battery_counts = (
    df["Battery"]
    .value_counts()
)

# Calculate percentages
total_vehicles = battery_counts.sum()

battery_percentages = (
    battery_counts / total_vehicles * 100
)

# ---------------------------------------------------------
# CREATE FIGURE
# ---------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(11, 7)
)

# ---------------------------------------------------------
# BAR CHART
# ---------------------------------------------------------

bars = ax.bar(
    battery_counts.index,
    battery_counts.values,
    color="#2563EB",
    width=0.6
)

# ---------------------------------------------------------
# VALUE + PERCENTAGE LABELS
# ---------------------------------------------------------

for bar, count, percentage in zip(
    bars,
    battery_counts.values,
    battery_percentages.values
):

    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.8,
        f"{int(count)}  ({percentage:.1f}%)",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold"
    )

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

ax.set_title(
    "Electric Vehicle Battery Type Distribution",
    fontsize=18,
    fontweight="bold",
    pad=15
)

# ---------------------------------------------------------
# AXIS LABELS
# ---------------------------------------------------------

ax.set_xlabel(
    "Battery Type",
    fontsize=11,
    fontweight="bold"
)

ax.set_ylabel(
    "Number of Vehicles",
    fontsize=11,
    fontweight="bold"
)

# ---------------------------------------------------------
# ROTATE LABELS
# ---------------------------------------------------------

plt.xticks(
    rotation=20,
    ha="right"
)

# ---------------------------------------------------------
# GRID
# ---------------------------------------------------------

ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

# ---------------------------------------------------------
# REMOVE TOP / RIGHT BORDER
# ---------------------------------------------------------

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ---------------------------------------------------------
# ADD SPACE FOR LABELS
# ---------------------------------------------------------

ax.set_ylim(
    0,
    battery_counts.max() + 8
)

# ---------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------

plt.tight_layout()

# ---------------------------------------------------------
# SAVE
# ---------------------------------------------------------

plt.savefig(
    "visualizations/battery_type_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

# ---------------------------------------------------------
# DISPLAY
# ---------------------------------------------------------

plt.show()

# =========================================================
# VISUALIZATION 19
# VEHICLE CATEGORY DISTRIBUTION
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Count vehicle categories
category_counts = (
    df["Category"]
    .value_counts()
    .sort_values(ascending=True)
)

# Calculate percentages
total_vehicles = category_counts.sum()

category_percentages = (
    category_counts / total_vehicles * 100
)

# ---------------------------------------------------------
# CREATE FIGURE
# ---------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(11, 8)
)

# ---------------------------------------------------------
# BAR CHART
# ---------------------------------------------------------

bars = ax.barh(
    category_counts.index,
    category_counts.values,
    color="#2563EB",
    height=0.65
)

# ---------------------------------------------------------
# VALUE + PERCENTAGE LABELS
# ---------------------------------------------------------

for bar, count, percentage in zip(
    bars,
    category_counts.values,
    category_percentages.values
):

    ax.text(
        bar.get_width() + 0.3,
        bar.get_y() + bar.get_height() / 2,
        f"{int(count)}  ({percentage:.1f}%)",
        va="center",
        fontsize=10,
        fontweight="bold"
    )

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

ax.set_title(
    "Electric Vehicle Category Distribution",
    fontsize=18,
    fontweight="bold",
    pad=15
)

# ---------------------------------------------------------
# AXIS LABELS
# ---------------------------------------------------------

ax.set_xlabel(
    "Number of Vehicles",
    fontsize=11,
    fontweight="bold"
)

ax.set_ylabel(
    "Vehicle Category",
    fontsize=11,
    fontweight="bold"
)

# ---------------------------------------------------------
# GRID
# ---------------------------------------------------------

ax.grid(
    axis="x",
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

# ---------------------------------------------------------
# REMOVE TOP / RIGHT BORDER
# ---------------------------------------------------------

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ---------------------------------------------------------
# ADD SPACE FOR LABELS
# ---------------------------------------------------------

ax.set_xlim(
    0,
    category_counts.max() + 7
)

# ---------------------------------------------------------
# LAYOUT
# ---------------------------------------------------------

plt.tight_layout()

# ---------------------------------------------------------
# SAVE
# ---------------------------------------------------------

plt.savefig(
    "visualizations/vehicle_category_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

# ---------------------------------------------------------
# DISPLAY
# ---------------------------------------------------------

plt.show()

# =========================================================
# VISUALIZATION 20
# EV SPECIFICATION CORRELATION HEATMAP
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

# ---------------------------------------------------------
# 1. LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# ---------------------------------------------------------
# 2. NUMERICAL COLUMNS
# ---------------------------------------------------------

numerical_columns = [
    "Price",
    "Battery Capacity kWh",
    "Top Speed kmph",
    "Range City km",
    "Range Highway km",
    "Motor Power Kw",
    "Torque Nm",
    "Charging Time 0 100 Hr"
]

# ---------------------------------------------------------
# 3. CONVERT TO NUMERIC
# ---------------------------------------------------------

for column in numerical_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

# ---------------------------------------------------------
# 4. CREATE CORRELATION MATRIX
# ---------------------------------------------------------

correlation_matrix = df[
    numerical_columns
].corr()

# ---------------------------------------------------------
# 5. CREATE FIGURE
# ---------------------------------------------------------

fig = plt.figure(
    figsize=(14, 10.5),
    facecolor="white"
)

# ---------------------------------------------------------
# 6. MAIN TITLE & SUBTITLE
# ---------------------------------------------------------

fig.text(
    0.5,
    0.965,
    "EV Specification Correlation Heatmap",
    ha="center",
    va="center",
    fontsize=22,
    fontweight="bold",
    color="#0B1F3A"
)

fig.text(
    0.5,
    0.925,
    "Inter-relationship Analysis Across 8 Key EV Performance, Battery & Pricing Attributes",
    ha="center",
    va="center",
    fontsize=12.5,
    color="#444444"
)

# ---------------------------------------------------------
# 7. SUMMARY CARDS
# ---------------------------------------------------------

summary_items = [
    ("Strongest Pair", "City & Hwy Range (0.97)", "#16C60C"),
    ("Top Price Driver", "Motor Power & Torque (0.91)", "#087CF0"),
    ("Key Range Factor", "Battery Capacity (0.95-0.97)", "#7B4DFF"),
    ("Lowest Correlation", "Torque vs Charge (0.62)", "#FF8A00")
]

box_positions = [
    (0.07, 0.810),
    (0.30, 0.810),
    (0.53, 0.810),
    (0.76, 0.810)
]

for (label, value, color), (x, y) in zip(summary_items, box_positions):
    box = FancyBboxPatch(
        (x, y),
        0.19,
        0.070,
        boxstyle="round,pad=0.01,rounding_size=0.02",
        linewidth=1,
        edgecolor="#D9E2E8",
        facecolor="white",
        transform=fig.transFigure
    )
    fig.add_artist(box)

    fig.text(
        x + 0.095,
        y + 0.046,
        label,
        ha="center",
        va="center",
        fontsize=8.5,
        color="#555555"
    )

    fig.text(
        x + 0.095,
        y + 0.020,
        value,
        ha="center",
        va="center",
        fontsize=10.5,
        fontweight="bold",
        color=color
    )

# ---------------------------------------------------------
# 8. HEATMAP MAIN AXES & COLORBAR AXES
# ---------------------------------------------------------

ax = fig.add_axes([0.18, 0.29, 0.58, 0.48])
cax = fig.add_axes([0.78, 0.29, 0.025, 0.48])

# ---------------------------------------------------------
# 9. DISPLAY LABELS
# ---------------------------------------------------------

display_labels = [
    "Price",
    "Battery Capacity",
    "Top Speed",
    "City Range",
    "Highway Range",
    "Motor Power",
    "Torque",
    "Charging Time"
]

# ---------------------------------------------------------
# 10. DRAW HEATMAP
# ---------------------------------------------------------

cmap = plt.get_cmap("YlGnBu")

image = ax.imshow(
    correlation_matrix,
    cmap=cmap,
    vmin=0.5,
    vmax=1.0,
    aspect="equal"
)

# ---------------------------------------------------------
# 11. TICKS AND ALIGNMENT
# ---------------------------------------------------------

ax.set_xticks(range(len(display_labels)))
ax.set_yticks(range(len(display_labels)))

ax.set_xticklabels(
    display_labels,
    rotation=35,
    ha="right",
    rotation_mode="anchor",
    fontsize=10,
    fontweight="600",
    color="#1E293B"
)

ax.set_yticklabels(
    display_labels,
    rotation=0,
    ha="right",
    fontsize=10,
    fontweight="600",
    color="#1E293B"
)

# ---------------------------------------------------------
# 12. CELL VALUES & DYNAMIC CONTRAST COLORING
# ---------------------------------------------------------

for i in range(len(numerical_columns)):
    for j in range(len(numerical_columns)):
        val = correlation_matrix.iloc[i, j]
        
        # Select white text on dark background cells (>0.85), dark navy text on lighter cells
        text_color = "white" if val > 0.85 else "#0F172A"
        
        ax.text(
            j,
            i,
            f"{val:.2f}",
            ha="center",
            va="center",
            fontsize=10.5,
            fontweight="bold",
            color=text_color
        )

# ---------------------------------------------------------
# 13. GRID SEPARATORS
# ---------------------------------------------------------

ax.set_xticks(
    [x - 0.5 for x in range(1, len(numerical_columns))],
    minor=True
)

ax.set_yticks(
    [y - 0.5 for y in range(1, len(numerical_columns))],
    minor=True
)

ax.grid(
    which="minor",
    color="white",
    linestyle="-",
    linewidth=2.5
)

ax.tick_params(
    which="minor",
    bottom=False,
    left=False
)

# Remove outer spines
for spine in ax.spines.values():
    spine.set_visible(False)

# ---------------------------------------------------------
# 14. COLORBAR STYLING
# ---------------------------------------------------------

colorbar = fig.colorbar(
    image,
    cax=cax
)

colorbar.set_label(
    "Correlation Coefficient",
    fontsize=11,
    fontweight="bold",
    labelpad=10,
    color="#0B1F3A"
)

colorbar.ax.tick_params(labelsize=10)
colorbar.outline.set_visible(False)

# ---------------------------------------------------------
# 15. INSIGHT BOX AT BOTTOM
# ---------------------------------------------------------

insight = (
    "Key Takeaways: Range metrics (City & Highway) show near-perfect correlation (0.97) with Battery Capacity.\n"
    "Motor Power & Torque are the strongest drivers of EV Price (0.91 correlation), while Charging Time moderately correlates (0.65-0.78) with Battery Capacity."
)

fig.text(
    0.5,
    0.055,
    insight,
    ha="center",
    va="center",
    fontsize=10,
    color="#263238",
    bbox=dict(
        boxstyle="round,pad=0.55",
        facecolor="#F8FFFA",
        edgecolor="#A8DDB5",
        linewidth=1.3
    )
)

# ---------------------------------------------------------
# 16. SAVE VISUALIZATION
# ---------------------------------------------------------

plt.savefig(
    "visualizations/ev_specification_correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

# ---------------------------------------------------------
# 17. DISPLAY
# ---------------------------------------------------------
"""

# =========================================================
# PIE CHART — VEHICLE TYPE DISTRIBUTION
# =========================================================

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

# ---------------------------------------------------------
# 1. LOAD DATA
# ---------------------------------------------------------

df = pd.read_csv("data/firebase_clean.csv")

# Count vehicle types
vehicle_counts = df["Vehicle Type"].value_counts()
vehicle_types = ["Car", "Scooter", "Bike"]
vehicle_counts = vehicle_counts.reindex(vehicle_types)
total_vehicles = int(vehicle_counts.sum())
vehicle_percentages = (vehicle_counts / total_vehicles) * 100

# ---------------------------------------------------------
# 2. CREATE FIGURE
# ---------------------------------------------------------

fig = plt.figure(
    figsize=(13, 9.5),
    facecolor="white"
)

# ---------------------------------------------------------
# 3. MAIN TITLE & SUBTITLE
# ---------------------------------------------------------

fig.text(
    0.5,
    0.965,
    "Electric Vehicle Distribution by Type",
    ha="center",
    va="center",
    fontsize=22,
    fontweight="bold",
    color="#0B1F3A"
)

fig.text(
    0.5,
    0.925,
    f"Overall Breakdown of {total_vehicles} Electric Vehicles in the Dataset",
    ha="center",
    va="center",
    fontsize=12.5,
    color="#555555"
)

# ---------------------------------------------------------
# 4. SUMMARY CARDS
# ---------------------------------------------------------

summary_items = [
    ("Total Vehicles", f"{total_vehicles} EVs", "#10B981"),
    ("Dominant Type", f"Car ({vehicle_counts['Car']})", "#0EA5E9"),
    ("Scooter Share", f"{vehicle_percentages['Scooter']:.1f}%", "#6366F1"),
    ("Bike Share", f"{vehicle_percentages['Bike']:.1f}%", "#F59E0B")
]

box_positions = [
    (0.07, 0.810),
    (0.30, 0.810),
    (0.53, 0.810),
    (0.76, 0.810)
]

for (label, value, color), (x, y) in zip(summary_items, box_positions):
    box = FancyBboxPatch(
        (x, y),
        0.19,
        0.070,
        boxstyle="round,pad=0.01,rounding_size=0.02",
        linewidth=1,
        edgecolor="#D9E2E8",
        facecolor="white",
        transform=fig.transFigure
    )
    fig.add_artist(box)

    fig.text(
        x + 0.095,
        y + 0.046,
        label,
        ha="center",
        va="center",
        fontsize=8.5,
        color="#555555"
    )

    fig.text(
        x + 0.095,
        y + 0.020,
        value,
        ha="center",
        va="center",
        fontsize=10.5,
        fontweight="bold",
        color=color
    )

# ---------------------------------------------------------
# 5. MAIN DONUT CHART AXIS
# ---------------------------------------------------------

ax = fig.add_axes([0.10, 0.16, 0.52, 0.58])

colors = ["#0EA5E9", "#6366F1", "#F59E0B"]
explode = [0.04, 0.02, 0.02]

wedges, texts, autotexts = ax.pie(
    vehicle_counts.values,
    labels=None,
    autopct="%1.1f%%",
    startangle=140,
    explode=explode,
    pctdistance=0.74,
    colors=colors,
    wedgeprops=dict(
        width=0.44,
        edgecolor="white",
        linewidth=3.5
    )
)

# Percentage styling inside donut slices
for autotext in autotexts:
    autotext.set_fontsize(12)
    autotext.set_fontweight("bold")
    autotext.set_color("white")

# Donut Center Badge
ax.text(0, 0.10, str(total_vehicles), ha="center", va="center", fontsize=28, fontweight="bold", color="#0B1F3A")
ax.text(0, -0.10, "TOTAL EVs", ha="center", va="center", fontsize=9.5, fontweight="bold", color="#64748B")

ax.axis("equal")

# ---------------------------------------------------------
# 6. SIDE LEGEND / BREAKDOWN CARD
# ---------------------------------------------------------

legend_ax = fig.add_axes([0.65, 0.24, 0.28, 0.44])
legend_ax.axis("off")

card_bg = FancyBboxPatch(
    (0, 0),
    1,
    1,
    boxstyle="round,pad=0.03,rounding_size=0.04",
    linewidth=1.2,
    edgecolor="#E2E8F0",
    facecolor="#F8FAFC",
    transform=legend_ax.transAxes
)
legend_ax.add_artist(card_bg)

legend_ax.text(0.5, 0.88, "Vehicle Type Breakdown", ha="center", va="center", fontsize=13, fontweight="bold", color="#0B1F3A", transform=legend_ax.transAxes)

y_positions = [0.65, 0.42, 0.19]
for type_name, count, pct, col, y_pos in zip(vehicle_types, vehicle_counts, vehicle_percentages, colors, y_positions):
    circle = plt.Circle((0.12, y_pos), 0.04, color=col, transform=legend_ax.transAxes)
    legend_ax.add_artist(circle)
    
    legend_ax.text(0.22, y_pos, type_name, ha="left", va="center", fontsize=11.5, fontweight="bold", color="#1E293B", transform=legend_ax.transAxes)
    legend_ax.text(0.88, y_pos, f"{count}  ({pct:.1f}%)", ha="right", va="center", fontsize=11, fontweight="600", color="#475569", transform=legend_ax.transAxes)

# ---------------------------------------------------------
# 7. INSIGHT BOX AT BOTTOM
# ---------------------------------------------------------

insight = (
    f"Key Takeaways: Cars represent the largest EV category ({vehicle_percentages['Car']:.1f}%, 47 models), "
    f"followed by Scooters ({vehicle_percentages['Scooter']:.1f}%, 39 models)\n"
    f"and Bikes ({vehicle_percentages['Bike']:.1f}%, 32 models). The EV market shows strong diversification across passenger & commuter segments."
)

fig.text(
    0.5,
    0.055,
    insight,
    ha="center",
    va="center",
    fontsize=10,
    color="#263238",
    bbox=dict(
        boxstyle="round,pad=0.55",
        facecolor="#F8FFFA",
        edgecolor="#A8DDB5",
        linewidth=1.3
    )
)

# ---------------------------------------------------------
# 8. SAVE & DISPLAY
# ---------------------------------------------------------

plt.savefig(
    "visualizations/vehicle_type_distribution_pie.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()
