# Data Dictionary

## 1. Historical Sales Dataset

Source: Kaggle Store Item Demand Forecasting Challenge.

| Column | Description |
|---|---|
| date | Historical sales date |
| store | Store identifier |
| item | Product identifier |
| sales | Units sold |

## 2. Synthetic Inventory Dataset

Source: Generated synthetically for this project.

| Column | Description |
|---|---|
| warehouse_id | Synthetic warehouse identifier |
| store | Associated store identifier |
| item | Product identifier |
| supplier_id | Assigned supplier |
| on_hand | Synthetic available inventory |
| on_order | Synthetic incoming inventory |
| avg_daily_demand | Historical average demand |
| lead_time_days | Synthetic supplier lead time |
| unit_cost | Synthetic unit procurement cost |
| holding_cost_per_unit_day | Synthetic daily holding cost |
| moq | Synthetic minimum order quantity |
| data_type | Synthetic data indicator |

## 3. Synthetic Supplier Dataset

| Column | Description |
|---|---|
| supplier_id | Supplier identifier |
| supplier_name | Fictional supplier name |
| lead_time_days | Synthetic delivery lead time |
| reliability_score | Synthetic reliability assumption |

## 4. Synthetic Item-Supplier Mapping

| Column | Description |
|---|---|
| item | Product identifier |
| supplier_id | Assigned supplier |
| unit_cost | Synthetic product cost |
| holding_cost_per_unit_day | Synthetic holding cost |
| moq | Minimum order quantity |

## 5. Synthetic Warehouse Capacity

| Column | Description |
|---|---|
| warehouse_id | Synthetic warehouse identifier |
| current_stock_units | Initial stock |
| capacity_units | Maximum assumed inventory capacity |
| utilization_pct | Current capacity utilization |
| data_type | Synthetic data indicator |

**Disclaimer:** Operational inventory, supplier, cost, lead-time and capacity information is synthetically generated for demonstration and experimentation. It does not represent real company or supplier records.