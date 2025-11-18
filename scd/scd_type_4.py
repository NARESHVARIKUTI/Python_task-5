import pandas as pd

def scd_4_update(customers, new):
    """
    SCD Type 4:
    - Dimension table keeps only the latest version
    - History table stores all old versions
    """

    dim_df = customers.copy()
    new_df = new.copy()

    history_rows = []

    for _, new_row in new_df.iterrows():
        cid = new_row["customer_id"]

        # Find matching record
        existing = dim_df[dim_df["customer_id"] == cid]

        # CASE 1: New customer → insert into dimension
        if existing.empty:
            dim_df = pd.concat([dim_df, pd.DataFrame([new_row.to_dict()])], ignore_index=True)
            continue

        # CASE 2: Existing → move old version to history
        old_record = existing.iloc[0].to_dict()
        history_rows.append(old_record)

        # Update dimension table with new values
        idx = existing.index[0]
        for col in new_row.index:
            dim_df.at[idx, col] = new_row[col]

    # Create history table
    history_df = pd.DataFrame(history_rows)

    return dim_df, history_df
