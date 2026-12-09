from datetime import datetime


class ElectricityBill:
    COMPANY_NAME = "TGSPDCL (Southern Power Distribution Company of Telangana Ltd.)"

    def __init__(self, consumer_id, meter_id, name, units, category, billing_month, billing_year):
        # Convert IDs and Name to UPPERCASE automatically
        self.consumer_id = consumer_id.strip().upper()
        self.meter_id = meter_id.strip().upper()
        self.name = name.strip().upper()
        self.units = units
        self.category = category
        self.billing_month = billing_month
        self.billing_year = billing_year
        self.billing_period = f"{billing_month} {billing_year}"
        self.bill_datetime = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    def validate_ids(self):
        """Checks if Consumer ID and Meter ID match the category prefix + numbers."""
        if self.category == "Domestic":
            expected_cid = "USCDOM"
            expected_mid = "MTRDOM"
        else:
            expected_cid = "USCCOM"
            expected_mid = "MTRCOM"

        # Check prefix and verify the remaining characters are digits
        if not (self.consumer_id.startswith(expected_cid) and self.consumer_id[6:].isdigit()):
            return False, f"For {self.category}, Consumer ID must start with {expected_cid} followed by numbers (e.g., {expected_cid}12345)."

        if not (self.meter_id.startswith(expected_mid) and self.meter_id[6:].isdigit()):
            return False, f"For {self.category}, Meter ID must start with {expected_mid} followed by numbers (e.g., {expected_mid}9876)."

        return True, "Valid"

    def calculate_usage_charges(self):
        """Function 1: Computes slab-wise energy usage charges and builds the breakdown text."""
        slab_lines = []

        if self.category == "Domestic":
            if self.units <= 100:
                usage_charge = self.units * 3.0
                slab_lines.append(f"  0 - 100 units   : {self.units} x Rs.3.00 = Rs.{usage_charge:.2f}")

            elif self.units <= 200:
                slab1 = 100 * 3.0
                rem_units = self.units - 100
                slab2 = rem_units * 5.0
                usage_charge = slab1 + slab2
                slab_lines.append(f"  First 100 units : 100 x Rs.3.00 = Rs.{slab1:.2f}")
                slab_lines.append(f"  Next  100 units : {rem_units} x Rs.5.00 = Rs.{slab2:.2f}")

            else:
                slab1 = 100 * 3.0
                slab2 = 100 * 5.0
                rem_units = self.units - 200
                slab3 = rem_units * 8.0
                usage_charge = slab1 + slab2 + slab3
                slab_lines.append(f"  First 100 units : 100 x Rs.3.00 = Rs.{slab1:.2f}")
                slab_lines.append(f"  Next  100 units : 100 x Rs.5.00 = Rs.{slab2:.2f}")
                slab_lines.append(f"  Above 200 units : {rem_units} x Rs.8.00 = Rs.{slab3:.2f}")

        else:  # Commercial
            if self.units <= 100:
                usage_charge = self.units * 7.5
                slab_lines.append(f"  0 - 100 units   : {self.units} x Rs.7.50 = Rs.{usage_charge:.2f}")
            else:
                slab1 = 100 * 7.5
                rem_units = self.units - 100
                slab2 = rem_units * 10.0
                usage_charge = slab1 + slab2
                slab_lines.append(f"  First 100 units : 100 x Rs.7.50  = Rs.{slab1:.2f}")
                slab_lines.append(f"  Above 100 units : {rem_units} x Rs.10.00 = Rs.{slab2:.2f}")

        # Join all slab lines into one clean multi-line string
        slab_breakdown = "\n".join(slab_lines)
        return usage_charge, slab_breakdown

    def calculate_final_bill(self):
        """Function 2: Adds fixed charges, customer charges, duty, and GST."""
        usage_charge, slab_breakdown = self.calculate_usage_charges()

        if self.category == "Domestic":
            fixed_charge = 50.0
            customer_charge = 25.0
        else:
            fixed_charge = 150.0
            customer_charge = 50.0

        electricity_duty = self.units * 0.06
        subtotal = usage_charge + fixed_charge + customer_charge + electricity_duty
        gst = subtotal * 0.18
        grand_total = subtotal + gst

        return {
            "usage_charge": usage_charge,
            "slab_breakdown": slab_breakdown,
            "fixed_charge": fixed_charge,
            "customer_charge": customer_charge,
            "electricity_duty": electricity_duty,
            "gst": gst,
            "grand_total": grand_total
        }

    def format_receipt(self, bill_details):
        """Formats the receipt with full slab computations."""
        receipt = f"""
==================================================================
  {self.COMPANY_NAME}
==================================================================
Generated On  : {self.bill_datetime}
Billing Period: {self.billing_period}
Consumer ID   : {self.consumer_id}
Meter ID      : {self.meter_id}
Consumer Name : {self.name}
Category      : {self.category}
Units Consumed: {self.units} kWh
------------------------------------------------------------------
SLAB COMPUTATION:
{bill_details['slab_breakdown']}
------------------------------------------------------------------
Total Usage Charges  : Rs. {bill_details['usage_charge']:.2f}
Fixed Charges        : Rs. {bill_details['fixed_charge']:.2f}
Customer Charges     : Rs. {bill_details['customer_charge']:.2f}
Electricity Duty     : Rs. {bill_details['electricity_duty']:.2f}
GST (18%)            : Rs. {bill_details['gst']:.2f}
------------------------------------------------------------------
TOTAL AMOUNT PAYABLE : Rs. {bill_details['grand_total']:.2f}
==================================================================
"""
        return receipt

    def save_record(self, bill_details):
        """Stores the record under its [Month Year] section in data.txt."""
        section_header = f"[{self.billing_period}]\n"
        new_entry = (
            f"  - {self.bill_datetime} | CID: {self.consumer_id} | MID: {self.meter_id} | "
            f"{self.name} | {self.category} | {self.units} kWh | Total: Rs.{bill_details['grand_total']:.2f}\n"
        )

        try:
            with open("data.txt", "r") as file:
                lines = file.readlines()
        except FileNotFoundError:
            lines = []

        if section_header in lines:
            header_index = lines.index(section_header)
            lines.insert(header_index + 1, new_entry)
        else:
            if len(lines) > 0 and not lines[-1].endswith("\n"):
                lines.append("\n")
            lines.append(f"\n{section_header}")
            lines.append(new_entry)

        with open("data.txt", "w") as file:
            file.writelines(lines)


def read_all_records():
    """Reads all stored bills from data.txt."""
    try:
        with open("data.txt", "r") as file:
            return file.read()
    except FileNotFoundError:
        return ""