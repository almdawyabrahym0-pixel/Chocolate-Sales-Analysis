# Chocolate-Sales-Analysis
"Comprehensive data analysis of chocolate sales performance, featuring revenue insights, geographical trends, and strategic business recommendations using Excel and Power BI."

🍫 Chocolate Sales Analysis Project
📖 Project Overview
This project focuses on performing an end-to-end data analysis of a global chocolate sales dataset. The project demonstrates proficiency in data preprocessing, cleaning, exploratory data analysis (EDA), and database integration using Python and SQL Server.

🛠 Tech Stack
Language: Python (Pandas)

Database: SQL Server

Environment: Jupyter Notebook

Key Tasks: Data cleaning, handling missing values, standardizing formats, and analytical querying.

⚙️ Workflow & Data Pipeline
The analysis followed a rigorous pipeline:

Data Cleaning:

Handled missing values in Discount_Pct, Price_per_Box, Marketing_Spend, and Amount using median imputation.

Standardized text data (Products, Countries, Channels, Salespeople) using string stripping and title casing.

Cleaned monetary data by removing symbols and converting to numeric types.

Validated data integrity by removing duplicates and filtering out illogical records.

Database Integration:

Exported cleaned datasets for reporting.

Automated data migration into SQL Server for advanced querying and business intelligence readiness.

📊 Analytical Insights (SQL Capabilities)
The project utilizes advanced SQL techniques to extract business value, including:

Performance Metrics: Aggregation of total revenue and average order values.

Product Performance: Identifying top-selling products by volume and revenue.

Regional Analysis: Sales breakdowns by country to pinpoint key markets.

Time-Series Analysis: Tracking monthly sales trends over time.

Window Functions: Using RANK() to evaluate salesperson performance per region.

Dashboard Readiness: Creation of SQL VIEW objects specifically for integration with Power BI.

📂 Repository Contents
Chocolate_Sales.csv: The raw dataset.

Cleaned_Chocolate_Sales.xlsx: The final processed file ready for presentation.

Data_Cleaning_Analysis.ipynb: The Jupyter Notebook containing the full Python ETL process.

SQL_Analytics_Queries.sql: A collection of SQL queries used for business intelligence reporting.

🚀 Future Enhancements
Incorporating more advanced visualizations using Power BI/Tableau.

Automating the ETL process to sync directly with live data sources.

💡 How to use:
Ensure you have the required Python libraries installed: pip install pandas sqlalchemy pyodbc.

Update the connection strings in the notebook to match your local SQL Server instance.

Run the notebook to process the data and export it to your database.
