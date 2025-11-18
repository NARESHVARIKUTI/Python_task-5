import pandas as pd
from datetime import datetime

def adding_customer_data_SCD_2(customers, new):
    """
    SCD Type 2 with:
    - start_date
    - end_date
    - current_flag
    """

    dim_df = customers.copy()
    new_df = new.copy()
    
    today = pd.to_datetime(datetime.today().date())

    # Ensure SCD columns exist
    if "current_flag" not in dim_df.columns:
        dim_df["current_flag"] = 1

    if "start_date" not in dim_df.columns:
        dim_df["start_date"] = today

    if "end_date" not in dim_df.columns:
        dim_df["end_date"] = pd.NaT

    # Fields to compare
    fields = ["name", "email", "phone", "address", "registration_date", "loyalty_status"]

    for _, new_row in new_df.iterrows():
        cid = new_row["customer_id"]

        # Fetch active record
        existing = dim_df[(dim_df["customer_id"] == cid) & (dim_df["current_flag"] == 1)]

        # CASE 1 — No existing record → Insert as new
        if existing.empty:
            new_row["current_flag"] = 1
            new_row["start_date"] = today
            new_row["end_date"] = pd.NaT
            dim_df = pd.concat([dim_df, pd.DataFrame([new_row.to_dict()])], ignore_index=True)
            continue

        # CASE 2 — Compare with active record
        existing_row = existing.iloc[0]

        changed = any(str(existing_row[f]) != str(new_row[f]) for f in fields)

        if not changed:
            continue  # No change → keep old version active

        # Close old version
        dim_df.loc[existing.index, "current_flag"] = 0
        dim_df.loc[existing.index, "end_date"] = today

        # Insert new version
        new_row["current_flag"] = 1
        new_row["start_date"] = today
        new_row["end_date"] = pd.NaT

        dim_df = pd.concat([dim_df, pd.DataFrame([new_row.to_dict()])], ignore_index=True)

    return dim_df
