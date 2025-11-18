import pyodbc

def connect_db():
    return pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=NARESHREDDY\\SQLEXPRESS13;'
        'DATABASE=connect_sql_server;'
        'Trusted_Connection=yes;'
        'Encrypt=no;'
    )

def load_dimension_table(customers):
    conn = connect_db()
    cursor = conn.cursor()

    for _, row in customers.iterrows():
        cursor.execute("""
            INSERT INTO dbo.dim_customer
            (customer_id, name, email, phone, address, registration_date,
             loyalty_status, prev_name, start_date, end_date, current_flag)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        row.customer_id,
        row.name,
        row.email,
        row.phone,
        row.address,
        row.registration_date,
        row.loyalty_status,
        getattr(row, "prev_name", None),
        getattr(row, "start_date", None),
        getattr(row, "end_date", None),
        getattr(row, "current_flag", 1)
        )

    conn.commit()
    cursor.close()
    conn.close()
