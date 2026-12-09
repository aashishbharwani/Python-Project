import streamlit as st
from classes import ElectricityBill, read_all_records

st.title("⚡ TGSPDCL Electricity Bill Generator")
st.subheader(":orange[Consumer Billing & Receipt Portal]")

# 1. Billing Period
months = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]
billing_month = st.selectbox("Select Billing Month:", months, index=11)  # December
billing_year = st.number_input("Enter Billing Year:", min_value=2000, max_value=2100, value=2026, step=1)

# 2. Category Selection (Placed above IDs so user sees the right format)
category = st.radio("Connection Category:", ["Domestic", "Commercial"])

# Show dynamic example placeholders based on category
if category == "Domestic":
    cid_example = "Example: USCDOM1001"
    mid_example = "Example: MTRDOM5001"
else:
    cid_example = "Example: USCCOM2001"
    mid_example = "Example: MTRCOM6001"

consumer_id = st.text_input("Consumer ID:", placeholder=cid_example)
meter_id = st.text_input("Meter ID:", placeholder=mid_example)
name = st.text_input("Consumer Name:", placeholder="Example: Abhishek Kumar")
units = st.number_input("Units Consumed (kWh):", min_value=0, step=1)

# 3. Generate & Validate
if st.button("Generate & Save Bill", type="primary"):
    if consumer_id == "" or meter_id == "" or name == "":
        st.error("Please fill in Consumer ID, Meter ID, and Consumer Name.")
    else:
        bill = ElectricityBill(
            consumer_id, meter_id, name, units, category, billing_month, billing_year
        )

        # Validate ID prefixes & digits
        is_valid, message = bill.validate_ids()

        if not is_valid:
            st.error(message)
        else:
            details = bill.calculate_final_bill()
            receipt_text = bill.format_receipt(details)
            bill.save_record(details)

            st.success(f"Bill generated and saved under {billing_month} {billing_year}!")
            st.code(receipt_text, language="text")

            st.download_button(
                label="Download Receipt",
                data=receipt_text,
                file_name=f"TGSPDCL_{bill.consumer_id}_{billing_month}_{billing_year}.txt"
            )

# 4. View Saved Records
st.subheader(":red[Saved Records by Billing Period]")
if st.button("View All Saved Bills"):
    records = read_all_records()
    if records == "":
        st.warning("No records found in data.txt yet.")
    else:
        st.text(records)