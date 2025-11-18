import pyodbc

def connect_db():
    return pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=NARESHREDDY\\SQLEXPRESS13;'
        'DATABASE=connect_sql_server;'
        'Trusted_Connection=yes;'
        'Encrypt=no;'
    )

conn = connect_db()
cursor = conn.cursor()

cursor.execute("""
IF NOT EXISTS (
    SELECT * 
    FROM INFORMATION_SCHEMA.TABLES 
    WHERE TABLE_NAME = 'dim_customer'
)
BEGIN
    CREATE TABLE dbo.dim_customer (
        surrogate_key INT IDENTITY(1,1) PRIMARY KEY,

        customer_id INT NOT NULL,

        name VARCHAR(100),
        email VARCHAR(150),
        phone VARCHAR(50),
        address VARCHAR(200),
        registration_date DATE,
        loyalty_status VARCHAR(50),

        prev_name VARCHAR(100),

        start_date DATE NOT NULL DEFAULT GETDATE(),
        end_date DATE NULL,
        current_flag BIT NOT NULL DEFAULT 1
    );
END
""")

conn.commit()
cursor.close()
conn.close()

print("dim_customer created in connect_sql_server.")
