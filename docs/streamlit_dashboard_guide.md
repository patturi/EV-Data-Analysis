# EV Data Analysis Streamlit Dashboard Guide

This guide explains how to run and use the fully interactive Streamlit application for the EV Data Analysis project. This application replaces the previous Power BI implementation.

## Prerequisites & Installation

The dashboard requires Python and the following packages: `streamlit`, `pandas`, `numpy`, and `plotly`.

To install the requirements, open your terminal or command prompt in the `EV-Data-Analysis` directory and run:

```bash
pip install -r requirements.txt
```

## Running the Dashboard

To launch the Streamlit application, run the following command in the `EV-Data-Analysis` directory:

```bash
streamlit run app.py
```

This will automatically open your default web browser and navigate to `http://localhost:8501`.

## Dashboard Navigation

The application uses a **Sidebar Navigation** panel on the left side of the screen.

### 1. EV Analytics Dashboard
This section visualizes the general Exploratory Data Analysis (EDA) of the EV dataset. It contains 6 subsections:
- **Executive Overview**: High-level KPIs and distribution charts.
- **Price Analysis**: Price distributions and top 10 most affordable/expensive EVs.
- **Battery & Range**: Scatter plots and rankings for battery efficiency and ranges.
- **Performance Analysis**: Top speed and motor power comparisons.
- **Charging Analysis**: Charging type distributions and fastest charging EVs.
- **EV Explorer**: An interactive data table containing all vehicle details.

### 2. Business Analysis Dashboard
This section focuses on data-driven business decisions based on the 20 analytical questions previously calculated in `notebooks/business_analysis.py`.
- **Business Executive Summary**: High-level recommendation KPIs.
- **Affordability & Value**: Vehicles ranked by Price and Overall Value.
- **Range & Battery Efficiency**: Vehicles ranked by Range per kWh.
- **Performance & Power**: Vehicles ranked by Performance per Lakh.
- **Charging & Travel**: Best EVs for City Commuting and Long Distance.
- **Overall EV Recommendation**: The final Top 10 EV list based on a weighted multi-metric score.

## Using Filters

In the left sidebar, below the navigation options, you will find the **Global Filters**:
- **Brand**: Filter all charts and metrics to a specific brand (e.g., Tata, Ola).
- **Vehicle Type**: Filter by Car, Scooter, or Bike.
- **Launch Status**: Filter by Available, Upcoming, or Concept.
- **Max Price**: Use the slider to restrict the analysis to vehicles below a specific price threshold.

*Note: Filtering the data updates both dashboards dynamically without requiring a page reload.*
