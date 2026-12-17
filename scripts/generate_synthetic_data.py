import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

BASE_DIR = Path("scripts/generate_synthetic_data.py").resolve().parent.parent

PROCESSED_DIR = BASE_DIR / "data" / "processed"

SYNTHETIC_DIR = BASE_DIR / "data" / "synthetic"

SYNTHETIC_DIR.mkdir(parents=True, exist_ok=True)

sales_df = pd.read_csv(
    PROCESSED_DIR / "cleaned_sales.csv",
    parse_dates=["date"]
)
recent_sales = sales_df[
    sales_df["date"] >= sales_df["date"].max() - pd.Timedelta(days=27)
]

#We will use these historical averages as the starting point for generating plausible synthetic inventory quantities.
#These are historical demand observations; the inventory values generated from them remain synthetic.

demand_stats = (
    recent_sales
    .groupby(["store", "item"])["sales"]
    .mean()
    .reset_index(name="avg_daily_demand")
)

print(demand_stats.head())

#Generate synthetic supplier information

supplier_ids = [
    f"SUP_{i:03d}" for i in range(1, 11)
]

suppliers_df = pd.DataFrame({
    "supplier_id": supplier_ids,

    "supplier_name": [
        f"Supplier_{i}" for i in range(1, 11)
    ],

    "lead_time_days": np.random.randint(
        3, 16, size=10
    ),

    "reliability_score": np.round(
        np.random.uniform(0.85, 0.99, size=10), 2
    )
})

suppliers_df["data_type"] = "synthetic"

print(suppliers_df.head())


#Generate item-supplier mapping
items = sorted(sales_df["item"].unique())

item_supplier_df = pd.DataFrame({
    "item": items,

    "supplier_id": np.random.choice(
        supplier_ids,
        size=len(items)
    ),

    "unit_cost": np.round(
        np.random.uniform(50, 500, size=len(items)), 2
    ),

    "holding_cost_per_unit_day": np.round(
        np.random.uniform(0.05, 1.5, size=len(items)), 2
    ),

    "moq": np.random.choice(
        [10, 20, 25, 50, 100],
        size=len(items)
    )
})

item_supplier_df["data_type"] = "synthetic"

print(item_supplier_df.head())

#Generate synthetic warehouse inventory

#First, merge the demand and supplier information.

inventory_df = demand_stats.merge(
    item_supplier_df,
    on="item",
    how="left"
)

inventory_df = inventory_df.merge(
    suppliers_df[
        ["supplier_id", "lead_time_days"]
    ],
    on="supplier_id",
    how="left"
)

#Now generate inventory.
inventory_df["warehouse_id"] = (
    inventory_df["store"].apply(
        lambda x: f"WH_{x:02d}"
    )
)

inventory_df["on_hand"] = np.maximum(
    0,
    np.round(
        inventory_df["avg_daily_demand"] *
        (inventory_df["lead_time_days"] + 14) *
        np.random.uniform(0.7, 1.4, size=len(inventory_df))
    ).astype(int)
)

inventory_df["on_order"] = np.random.randint(
    0, 101, size=len(inventory_df)
)

inventory_df["data_type"] = "synthetic"


# Select the relevant columns for the final inventory dataset
inventory_df = inventory_df[
    [
        "warehouse_id",
        "store",
        "item",
        "supplier_id",
        "on_hand",
        "on_order",
        "avg_daily_demand",
        "lead_time_days",
        "unit_cost",
        "holding_cost_per_unit_day",
        "moq",
        "data_type"
    ]
]

inventory_df.head()

#Generate warehouse capacity
warehouse_capacity_df = (
    inventory_df
    .groupby("warehouse_id")["on_hand"]
    .sum()
    .reset_index(name="current_stock_units")
)

warehouse_capacity_df["capacity_units"] = np.ceil(
    warehouse_capacity_df["current_stock_units"] * 1.5      #Why multiply by 1.5? We are assuming each warehouse has capacity approximately 50% greater than its generated initial inventory.This is a demonstration assumption, not an industry benchmark.
).astype(int)

warehouse_capacity_df["data_type"] = "synthetic"

warehouse_capacity_df["utilization_pct"] = (
    warehouse_capacity_df["current_stock_units"] /
    warehouse_capacity_df["capacity_units"]
) * 100

warehouse_capacity_df.head()

# save the generated synthetic datasets to CSV files
suppliers_df.to_csv(
    SYNTHETIC_DIR / "synthetic_suppliers.csv",
    index=False
)

item_supplier_df.to_csv(
    SYNTHETIC_DIR / "synthetic_item_supplier_mapping.csv",
    index=False
)

inventory_df.to_csv(
    SYNTHETIC_DIR / "synthetic_inventory.csv",
    index=False
)

warehouse_capacity_df.to_csv(
    SYNTHETIC_DIR / "synthetic_warehouse_capacity.csv",
    index=False
)

print("All synthetic datasets generated successfully!")