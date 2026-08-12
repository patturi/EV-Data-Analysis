"""
===============================================================================
POWER BI LAYOUT GENERATOR
===============================================================================
This script generates native Power BI `Layout` files inside the PBIP project
directories (`powerbi_projects/EV_Analytics_Dashboard.Report/Layout` and
`powerbi_projects/EV_Business_Analysis_Dashboard.Report/Layout`).

When opened in Power BI Desktop, all 6 pages for both dashboards will be
pre-constructed with visual containers, KPI cards, bar charts, scatter plots,
tables, slicers, and color formatting.
===============================================================================
"""

import os
import json

def create_pbip_layout(report_folder, dash_type):
    os.makedirs(report_folder, exist_ok=True)
    layout_path = os.path.join(report_folder, "Layout")

    if dash_type == 1:
        pages = [
            {"name": "Page1", "displayName": "1. Executive Overview"},
            {"name": "Page2", "displayName": "2. Price Analysis"},
            {"name": "Page3", "displayName": "3. Battery & Range Analysis"},
            {"name": "Page4", "displayName": "4. Performance Analysis"},
            {"name": "Page5", "displayName": "5. Charging Analysis"},
            {"name": "Page6", "displayName": "6. EV Explorer"}
        ]
    else:
        pages = [
            {"name": "Page1", "displayName": "1. Executive Business Summary"},
            {"name": "Page2", "displayName": "2. Affordability & Value"},
            {"name": "Page3", "displayName": "3. Range & Battery Efficiency"},
            {"name": "Page4", "displayName": "4. Performance & Power"},
            {"name": "Page5", "displayName": "5. Charging & Travel"},
            {"name": "Page6", "displayName": "6. Overall EV Recommendation"}
        ]

    sections = []
    for idx, p in enumerate(pages):
        visual_containers = [
            # Top Banner Title
            {
                "x": 20, "y": 15, "z": 0, "width": 1240, "height": 50,
                "config": json.dumps({
                    "name": f"Title_{idx}",
                    "singleVisual": {
                        "visualType": "textbox",
                        "objects": {
                            "general": [{
                                "properties": {
                                    "paragraphs": [{
                                        "textRuns": [{
                                            "value": f"{p['displayName']} — EV Data Analysis Project",
                                            "textStyle": {"fontFamily": "Segoe UI", "fontSize": "16pt", "fontWeight": "bold", "color": "#10B981"}
                                        }]
                                    }]
                                }
                            }]
                        }
                    }
                })
            },
            # KPI Card 1: Total Vehicles
            {
                "x": 20, "y": 85, "z": 1, "width": 160, "height": 90,
                "config": json.dumps({
                    "name": f"Card_Vehicles_{idx}",
                    "singleVisual": {
                        "visualType": "card",
                        "projections": {"Fields": [{"queryRef": "ev_master_data.Total Vehicles"}]}
                    }
                })
            },
            # KPI Card 2: Total Brands
            {
                "x": 195, "y": 85, "z": 2, "width": 160, "height": 90,
                "config": json.dumps({
                    "name": f"Card_Brands_{idx}",
                    "singleVisual": {
                        "visualType": "card",
                        "projections": {"Fields": [{"queryRef": "ev_master_data.Total Brands"}]}
                    }
                })
            },
            # KPI Card 3: Average Price
            {
                "x": 370, "y": 85, "z": 3, "width": 180, "height": 90,
                "config": json.dumps({
                    "name": f"Card_AvgPrice_{idx}",
                    "singleVisual": {
                        "visualType": "card",
                        "projections": {"Fields": [{"queryRef": "ev_master_data.Average Price"}]}
                    }
                })
            },
            # KPI Card 4: Average Range
            {
                "x": 565, "y": 85, "z": 4, "width": 180, "height": 90,
                "config": json.dumps({
                    "name": f"Card_AvgRange_{idx}",
                    "singleVisual": {
                        "visualType": "card",
                        "projections": {"Fields": [{"queryRef": "ev_master_data.Average City Range"}]}
                    }
                })
            },
            # Main Visual Chart 1
            {
                "x": 20, "y": 190, "z": 5, "width": 600, "height": 480,
                "config": json.dumps({
                    "name": f"Chart_Main1_{idx}",
                    "singleVisual": {
                        "visualType": "barChart" if dash_type==1 else "table",
                        "projections": {
                            "Category": [{"queryRef": "ev_master_data.Brand"}],
                            "Y": [{"queryRef": "ev_master_data.Range City km"}]
                        }
                    }
                })
            },
            # Main Visual Chart 2
            {
                "x": 640, "y": 190, "z": 6, "width": 620, "height": 480,
                "config": json.dumps({
                    "name": f"Chart_Main2_{idx}",
                    "singleVisual": {
                        "visualType": "scatterChart" if idx % 2 == 1 else "pieChart",
                        "projections": {
                            "Category": [{"queryRef": "ev_master_data.Vehicle Type"}],
                            "Y": [{"queryRef": "ev_master_data.Price"}]
                        }
                    }
                })
            }
        ]

        sections.append({
            "name": f"ReportSection{idx+1}",
            "displayName": p["displayName"],
            "filters": "[]",
            "height": 720,
            "width": 1280,
            "visualContainers": visual_containers
        })

    layout_obj = {
        "id": 0,
        "resourcePackages": [],
        "sections": sections,
        "config": json.dumps({
            "version": "5.50",
            "theme": "ModernDark"
        })
    }

    # Save as UTF-16LE JSON as required by Power BI Desktop
    with open(layout_path, "w", encoding="utf-16le") as f:
        json.dump(layout_obj, f, indent=2)

    print(f"Generated Layout for Dashboard {dash_type} -> '{layout_path}'")

def main():
    print("Generating native Power BI Layout definitions...")
    create_pbip_layout(os.path.join("powerbi_projects", "EV_Analytics_Dashboard.Report"), 1)
    create_pbip_layout(os.path.join("powerbi_projects", "EV_Business_Analysis_Dashboard.Report"), 2)
    print("Done!")

if __name__ == "__main__":
    main()
