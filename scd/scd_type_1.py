import pandas as pd

def adding_customer_data_SCD_1(existing_customers, new_customers):
    """
    SCD Type 1:
    Overwrite old values with new ones based on customer_id.
    """

    # Set index
    existing = existing_customers.set_index("customer_id")
    new = new_customers.set_index("customer_id")

    # Apply SCD1 overwrite
    existing.update(new)

    # Reset index
    return existing.reset_index()
