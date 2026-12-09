# ⚡ TGSPDCL Electricity Bill Generator

A clean, modular electricity billing portal built using **pure core Python** (OOP, conditional logic, string manipulation, and plain-text file handling) paired with a **Streamlit** web interface—no external data libraries like NumPy or Pandas required.

---

## 📁 Project Structure

```text
Electricity_Bill_Generator/
│
├── main.py         # Streamlit frontend UI (inputs, buttons, receipt display, download)
├── classes.py      # Pure Python backend (ElectricityBill class, slab math, validation, file I/O)
├── data.txt        # Plain-text database storing generated bills grouped by [Month Year]
└── README.md       # Project documentation
```

---

## ✨ Key Features

* **Category-Based ID Validation:** Automatically converts inputs to uppercase and verifies that Domestic IDs start with `USCDOM` / `MTRDOM` and Commercial IDs start with `USCCOM` / `MTRCOM`, followed strictly by digits.
* **Progressive Tariff Slab Breakdown:** Computes energy usage charges tier-by-tier and prints every step of the slab calculation on the receipt.
* **Complete Itemized Billing:** Calculates and displays Usage Charges, Fixed Charges, Customer Charges, Electricity Duty, and 18% GST, stamped with the current date and time.
* **Period-Grouped File Storage (`data.txt`):** Organizes saved records under `[Month Year]` headings using pure Python list and file operations (`readlines`, `index`, `insert`, `writelines`).
* **Receipt Export & History Viewer:** Lets users download their formatted receipt as a `.txt` file or view all saved billing records directly in the browser.

---

## 🧮 Tariff Structure Used

### 1. Domestic Connection (`USCDOM` / `MTRDOM`)
* **0 – 100 units:** ₹3.00 / unit
* **101 – 200 units:** ₹5.00 / unit
* **Above 200 units:** ₹8.00 / unit
* **Fixed Charge:** ₹50.00 | **Customer Charge:** ₹25.00

### 2. Commercial Connection (`USCCOM` / `MTRCOM`)
* **0 – 100 units:** ₹7.50 / unit
* **Above 100 units:** ₹10.00 / unit
* **Fixed Charge:** ₹150.00 | **Customer Charge:** ₹50.00

*(All bills include Electricity Duty at ₹0.06/unit and 18% GST on the subtotal.)*

---

## 🚀 How to Set Up & Run in VS Code

1. **Open the Project Folder:**
   * Open **VS Code**, go to **File > Open Folder...**, and select your project folder containing `main.py` and `classes.py`.

2. **Open the Integrated Terminal:**
   * Press `` Ctrl + ` `` (backtick) or go to **Terminal > New Terminal** in the top menu bar.

3. **Install Streamlit:**
   * Run the standard installation command in the VS Code terminal:
     ```bash
     pip install streamlit
     ```
   * *Note: If `pip` is not recognized, run this instead:*
     ```bash
     python -m pip install streamlit
     ```

4. **Match Your Python Interpreter:**
   * Check the bottom-right status bar in VS Code to ensure it matches the Python environment where Streamlit was installed. If needed, press `Ctrl + Shift + P`, type **Python: Select Interpreter**, and select the active Python installation.

5. **Launch the App:**
   ```bash
   streamlit run main.py
   ```
   *(Your default web browser will automatically open at `http://localhost:8501`.)*

---

## 🛠️ Technologies Used

* **Python 3** (Classes & Objects, `datetime`, String Slicing & Validation, File Handling)
* **Streamlit** (Interactive Web UI)
* **Visual Studio Code** (Development Environment)