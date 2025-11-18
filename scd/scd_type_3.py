import pandas as pd

def scd_3_update(customers, new):
    """
    SCD Type 3:
    - Track limited history (example: previous name)
    - Only updates current row, does NOT create new rows
    """

    dim_df = customers.copy()
    new_df = new.copy()

    # Create prev_name column if missing
    if "prev_name" not in dim_df.columns:
        dim_df["prev_name"] = None

    for _, new_row in new_df.iterrows():
        cid = new_row["customer_id"]

        # Find matching existing record
        existing = dim_df[dim_df["customer_id"] == cid]

        # CASE 1: Insert new record (never seen before)
        if existing.empty:
            new_record = new_row.to_dict()
            new_record["prev_name"] = None
            dim_df = pd.concat([dim_df, pd.DataFrame([new_record])], ignore_index=True)
            continue

        # CASE 2: Update existing record
        idx = existing.index[0]

        old_name = existing.iloc[0]["name"]
        new_name = new_row["name"]

        # Only update if name changed
        if old_name != new_name:
            dim_df.at[idx, "prev_name"] = old_name   # move old to history
            dim_df.at[idx, "name"] = new_name        # update with new value

    return dim_df
