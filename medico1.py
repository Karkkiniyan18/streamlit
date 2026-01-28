import streamlit as st
import pandas as pd
import numpy as np
import datetime
import matplotlib.pyplot as plt

# Function for user login
def user_login():
    st.title("User Login")
    email = st.text_input("Email")
    password = st.text_input("Password", type='password')
    mobile_number = st.text_input("Mobile Number")
    
    if st.button("Login"):
        # Implement authentication logic here
        st.success("Logged in successfully!")

# Function for sales and stocks tracking
def sales_stocks_tracking():
    st.title("Sales and Stocks Tracking")
    
    # Example data for sales and stocks
    data = {
        'Product': ['Product A', 'Product B', 'Product C'],
        'Sales': [100, 150, 80],
        'Stock': [20, 30, 10],
        'Expiry Date': [datetime.date(2023, 12, 1), datetime.date(2024, 1, 15), datetime.date(2024, 2, 10)]
    }
    
    df = pd.DataFrame(data)
    
    # Displaying data
    st.write("Sales and Stocks Data:")
    st.dataframe(df)
    
    # Expiry reminder
    today = datetime.date.today()
    df['Days to Expiry'] = (df['Expiry Date'] - today).dt.days
    expired = df[df['Days to Expiry'] < 0]
    if not expired.empty:
        st.warning("The following products are expired:")
        st.dataframe(expired)
    
    # Pie chart for highest sales and stocks
    st.write("Sales Pie Chart:")
    plt.figure(figsize=(8, 6))
    plt.pie(df['Sales'], labels=df['Product'], autopct='%1.1f%%')
    st.pyplot(plt)

    st.write("Stocks Pie Chart:")
    plt.figure(figsize=(8, 6))
    plt.pie(df['Stock'], labels=df['Product'], autopct='%1.1f%%')
    st.pyplot(plt)

# Main function to call other functions
def main():
    st.sidebar.title("Navigation")
    app_mode = st.sidebar.selectbox("Choose the app mode", ["Login", "Sales and Stocks Tracking"])
    
    if app_mode == "Login":
        user_login()
    elif app_mode == "Sales and Stocks Tracking":
        sales_stocks_tracking()

if __name__ == "__main__":
    main()
