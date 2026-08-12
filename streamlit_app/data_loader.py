import pandas as pd
import streamlit as st

@st.cache_data
def load_and_prepare_data():
    """
    Loads the EV dataset and calculates the necessary business analysis scores
    matching the methodology from notebooks/business_analysis.py.
    """
    try:
        df = pd.read_csv("data/firebase_clean.csv")
    except Exception as e:
        st.error(f"Error loading dataset: {e}")
        return pd.DataFrame()

    # Numeric columns
    numeric_columns = [
        "Price", "Battery Capacity kWh", "Top Speed kmph", "Range City km",
        "Range Highway km", "Charging Time 0 100 Hr", "Motor Power Kw",
        "Motor Power Ps", "Torque Nm", "Certified Range km", "Gradeability Percent"
    ]
    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Business Analysis Calculations
    
    # 4. Range per Lakh
    if "Range City km" in df.columns and "Price" in df.columns:
        df["Range per Lakh"] = df["Range City km"] / (df["Price"] / 100000)

    # 5. Range per kWh
    if "Range City km" in df.columns and "Battery Capacity kWh" in df.columns:
        df["Range per kWh"] = df["Range City km"] / df["Battery Capacity kWh"]
        
    # Min-Max normalization helper
    def min_max_scale(series):
        return (series - series.min()) / (series.max() - series.min())

    # Component Scores
    if "Price" in df.columns:
        df["Price Score"] = 1 - min_max_scale(df["Price"])
    else:
        df["Price Score"] = 0
        
    if "Range City km" in df.columns:
        df["Range Score"] = min_max_scale(df["Range City km"])
    else:
        df["Range Score"] = 0
        
    if "Battery Capacity kWh" in df.columns:
        df["Battery Score"] = min_max_scale(df["Battery Capacity kWh"])
    else:
        df["Battery Score"] = 0
        
    if "Top Speed kmph" in df.columns:
        df["Performance Score"] = min_max_scale(df["Top Speed kmph"])
    else:
        df["Performance Score"] = 0

    # 6. Overall Value Score
    df["Overall Value Score"] = (
        df["Price Score"] * 0.40 +
        df["Range Score"] * 0.30 +
        df["Battery Score"] * 0.15 +
        df["Performance Score"] * 0.15
    )

    # 15. Performance per Lakh
    if "Top Speed kmph" in df.columns and "Motor Power Kw" in df.columns and "Price" in df.columns:
        df["Performance per Lakh"] = (df["Top Speed kmph"] * df["Motor Power Kw"]) / (df["Price"] / 100000)

    # 17. Range Charging Score
    if "Range City km" in df.columns and "Charging Time 0 100 Hr" in df.columns:
        df["Range Charging Score"] = df["Range City km"] / df["Charging Time 0 100 Hr"]

    # 18. City Value Score
    if "Vehicle Type" in df.columns and "Range City km" in df.columns and "Price" in df.columns:
        # We calculate it for all and later filter in the dashboard if needed
        df["City Value Score"] = (df["Range City km"] / df["Price"]) * 100000

    # 19. Long Distance Score
    if "Range Highway km" in df.columns and "Range City km" in df.columns:
        df["Long Distance Score"] = (df["Range Highway km"] * 0.60) + (df["Range City km"] * 0.40)

    # 20. Overall Score
    df["Overall Score"] = (
        df["Price Score"] * 0.35 +
        df["Range Score"] * 0.30 +
        df["Battery Score"] * 0.15 +
        df["Performance Score"] * 0.20
    )

    return df

def filter_data(df, brand, vehicle_type, launch_status, max_price):
    """
    Applies global sidebar filters to the dataframe.
    """
    filtered = df.copy()
    
    if brand != "All":
        filtered = filtered[filtered["Brand"] == brand]
        
    if vehicle_type != "All":
        filtered = filtered[filtered["Vehicle Type"] == vehicle_type]
        
    if launch_status != "All":
        filtered = filtered[filtered["Launch Status"] == launch_status]
        
    filtered = filtered[filtered["Price"] <= max_price]
    
    return filtered
