import pandas as pd

def extract_customer_data():
    customers = pd.read_csv(
        r"C:\Python\us_customer_data 1 1.csv",
        encoding="latin1"         
    )
    return customers

def extract_new_data():
    new = pd.read_excel(
        r"C:\Users\91833\Downloads\New_data.xlsx",
        engine="openpyxl"          
    )
    return new
