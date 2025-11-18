import pandas as pd

def transform_customer_data(customers):

    # Filter duplicate values
    customers = customers.drop_duplicates(subset="customer_id", keep="first")

    # Clean and format name
    customers["name"] = customers["name"].astype(str).str.strip().str.title()

    # Create email if null
    customers["email"] = customers.apply(
        lambda row: f"{row['name'].lower().replace(' ', '')}@gmail.com"
        if pd.isna(row["email"]) or row["email"] == "" else row["email"],
        axis=1
    )

    # Remove letters/spaces from phone
    customers["phone"] = customers["phone"].astype(str).str.replace(
        r"[A-Za-z\s]", "", regex=True
    )

    # Add default phone if empty
    customers["phone"] = customers["phone"].apply(
        lambda p: "0000000000" if p == "" or pd.isna(p) else p
    )

    # Safely format phone
    customers["phone"] = customers["phone"].apply(
        lambda p: f"{p[:3]} ({p[3:6]})-{p[6:10]}" if len(p) >= 10 else p
    )

    # Convert to datetime
    customers["registration_date"] = pd.to_datetime(
        customers["registration_date"], errors="coerce"
    )

    return customers

