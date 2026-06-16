# ABC Sales Dashboard

## Overview

The ABC Sales Dashboard is a Python-based business analytics application that automates the analysis of monthly sales reports. The system reads sales data from a CSV file, calculates key performance indicators (KPIs), and generates a visual dashboard to help management understand sales performance and make data-driven decisions.

This project demonstrates the use of Object-Oriented Programming (OOP), data analysis using Pandas, and data visualization using Matplotlib.

---

## Business Use Case

ABC Company receives monthly sales reports containing information about products sold, regions, salespersons, quantities, and prices.

Manually analyzing these reports can be time-consuming and prone to errors. This application automates the process by:

* Reading monthly sales data
* Calculating revenue metrics
* Identifying top-performing regions and salespersons
* Analyzing product and category performance
* Generating a graphical dashboard
* Producing a management summary report

---

## Features

* Import sales data from CSV files
* Automatic revenue calculation
* Revenue analysis by region
* Revenue analysis by salesperson
* Revenue analysis by product
* Units sold analysis by category
* Dashboard generation using Matplotlib
* Summary report generation
* Modular Object-Oriented Design

---

## Technologies Used

* Python
* Pandas
* Matplotlib

---

## Project Structure

```text
ABC-Sales-Dashboard/
│
├── main.py
├── data_loader.py
├── sales_analyzer.py
├── dashboard_generator.py
├── ABC_SalesReport.csv
├── requirements.txt
└── README.md
```

---

## OOP Design

### DataLoader

Responsible for reading the CSV file and preparing the dataset for analysis.

### SalesAnalyzer

Performs business analytics calculations including:

* Revenue by Region
* Revenue by Salesperson
* Revenue by Product
* Units Sold by Category
* Total Revenue
* Total Orders

### DashboardGenerator

Creates a dashboard containing multiple visualizations:

* Revenue by Region
* Revenue by Salesperson
* Units Sold by Category
* Revenue by Product

---

## Dashboard Output

The generated dashboard contains four visualizations:

1. Revenue by Region
2. Revenue by Salesperson
3. Units Sold by Category
4. Revenue by Product

In addition, the application generates a summary report containing:

* Total Revenue
* Total Orders
* Best Performing Region
* Top Salesperson
* Highest Revenue Product
* Most Sold Category

---

## How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Execute the Application

```bash
python main.py
```

---

## Future Enhancements

* Export dashboard as image or PDF
* Interactive dashboard using Streamlit
* Email-based report generation
* Sales forecasting using Machine Learning

---

## Author

Tirthadeep Ghosh

Python Business Analytics Use Case Project
