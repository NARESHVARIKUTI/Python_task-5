import pandas as pd
from datetime import datetime

def scd_6_update(customers, new):
    """
    SCD Type 6 = SCD1 + SCD2 + SCD3
    - Overwrite (SCD1)
    - Add new version with start/end dates (SCD2)
    - Store previous value (SCD3)
    """

    dim_df = customers.copy()
    new_df = new.copy()

    today = pd.to_datetime(datetime.today().date())

    # Ensure required columns exist
    if "prev_name" not in dim_df.columns:
        dim_df["prev_name"] = None

    if "current_flag" not in dim_df.columns:
        dim_df["current_flag"] = 1

    if "start_date" not in dim_df.columns:
        dim_df["start_date"] = today

    if "end_date" not in dim_df.columns:
        dim_df["end_date"] = pd.NaT

    for _, new_row in new_df.iterrows():
        cid = new_row["customer_id"]

        # Get active record
        existing = dim_df[(dim_df["customer_id"] == cid) & (dim_df["current_flag"] == 1)]

        # CASE 1: No record → insert new
        if existing.empty:
            new_version = new_row.to_dict()
            new_version["prev_name"] = None
            new_version["current_flag"] = 1
            new_version["start_date"] = today
            new_version["end_date"] = pd.NaT

            dim_df = pd.concat([dim_df, pd.DataFrame([new_version])], ignore_index=True)
            continue

        # CASE 2: Existing record found
        old_row = existing.iloc[0]
        idx = existing.index[0]

        # If nothing changed → skip
        if old_row["name"] == new_row["name"]:
            continue

        # CLOSE OLD RECORD (SCD2)
        dim_df.at[idx, "current_flag"] = 0
        dim_df.at[idx, "end_date"] = today

        # CREATE NEW VERSION (SCD2 + SCD3)
        new_version = new_row.to_dict()
        new_version["prev_name"] = old_row["name"]  # SCD3
        new_version["current_flag"] = 1             # SCD2
        new_version["start_date"] = today
        new_version["end_date"] = pd.NaT

        dim_df = pd.concat([dim_df, pd.DataFrame([new_version])], ignore_index=True)

    return dim_df
