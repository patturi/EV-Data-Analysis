import pandas as pd

def format_currency(value):
    if pd.isna(value) or value == "Not Available":
        return "N/A"
    
    try:
        val = float(value)
    except (ValueError, TypeError):
        return "N/A"

    if val >= 10000000:
        return f"₹{val/10000000:.2f} Crore"
    elif val >= 100000:
        return f"₹{val/100000:.2f} Lakh"
    else:
        return f"₹{val:,.0f}"

def format_metric(value, unit, decimals=0):
    if pd.isna(value) or value == "Not Available":
        return "N/A"
    try:
        val = float(value)
    except (ValueError, TypeError):
        return "N/A"
        
    if decimals == 0:
        return f"{val:,.0f} {unit}"
    else:
        return f"{val:,.{decimals}f} {unit}"

def format_score(value, is_percentage=False):
    if pd.isna(value) or value == "Not Available":
        return "N/A"
    try:
        val = float(value)
    except (ValueError, TypeError):
        return "N/A"
        
    if is_percentage:
        return f"{val * 100:.2f}%"
    return f"{val:.4f}"
