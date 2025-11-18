import pandas as pd

from etl.extract import extract_customer_data, extract_new_data
from etl.transform import transform_customer_data

from scd.scd_type_1 import adding_customer_data_SCD_1
from scd.scd_type_2 import adding_customer_data_SCD_2
from scd.scd_type_3 import scd_3_update
from scd.scd_type_4 import scd_4_update
from scd.scd_type_6 import scd_6_update

# Loader
from etl.load import load_dimension_table


# --------------------------
# STEP 1: Extract
# --------------------------
customers_df = extract_customer_data()
new_df = extract_new_data()

# --------------------------
# STEP 2: Transform
# --------------------------
clean_customers_df = transform_customer_data(customers_df)
clean_new_df = transform_customer_data(new_df)

# --------------------------
# STEP 3: Apply SCD TYPE-1
# --------------------------
scd1_output = adding_customer_data_SCD_1(clean_customers_df, clean_new_df)

print("\n===== SCD TYPE-1 Output =====")
print(scd1_output)

# --------------------------
# STEP 4: Apply SCD TYPE-2
# --------------------------
scd2_output = adding_customer_data_SCD_2(scd1_output, clean_new_df)

print("\n===== SCD TYPE-2 Output =====")
print(scd2_output)

# --------------------------
# STEP 4: Apply SCD TYPE-3
# --------------------------
scd3_output = scd_3_update(scd1_output, clean_new_df)

print("\n===== SCD TYPE-3 Output =====")
print(scd3_output)

# --------------------------
# STEP 4: Apply SCD TYPE-4
# --------------------------

dim_latest, dim_history = scd_4_update(scd1_output, clean_new_df)

print("\n===== SCD TYPE-4 Dimension Table =====")
print(dim_latest)

print("\n===== SCD TYPE-4 History Table =====")
print(dim_history)

# --------------------------
# STEP 4: Apply SCD TYPE-6
# --------------------------


scd6_output = scd_6_update(scd1_output, clean_new_df)

print("\n===== SCD TYPE-6 OUTPUT =====")
print(scd6_output)

# ===========================
# 8. LOAD FINAL OUTPUT TO SQL
# ===========================
print("\nLoading SCD-6 output into SQL Server...")
load_dimension_table(scd6_output)
print("Load completed successfully!")