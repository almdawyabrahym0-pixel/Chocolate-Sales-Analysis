# Chocolate-Sales-Analysis

🍫 Chocolate Sales Analysis Project

📖 Project Overview
This project focuses on performing an end-to-end data analysis of a global chocolate sales dataset. The project demonstrates proficiency in data preprocessing, cleaning, exploratory data analysis (EDA), and dashboard reporting using Excel and Power BI.

🛠 Tech Stack
Tools: Excel, Power BI

Key Tasks: Data cleaning, handling missing values, standardizing formats, and analytical querying.

⚙️ Workflow & Data Pipeline
The analysis followed a rigorous pipeline:

Data Cleaning (Excel):

Handled missing values in Discount_Pct, Price_per_Box, Marketing_Spend, and Amount using median imputation.

Standardized text data (Products, Countries, Channels, Salespeople) using string trimming and consistent capitalization.

Cleaned monetary data by removing symbols and converting the values to numbers.

Validated data integrity by removing duplicates and filtering out illogical records.

Dashboard Reporting (Power BI):

Exported the cleaned dataset for reporting as Cleaned_Chocolate_Sales.xlsx.

Built the Power BI report from the cleaned data, with measures for revenue, average order value, and product, regional and monthly performance.

📊 Analytical Insights
The dashboard answers the questions that matter for the business, including:

Performance Metrics: Total revenue and average order values.

Product Performance: Top-selling products by volume and revenue.

Regional Analysis: Sales breakdowns by country to pinpoint key markets.

Time-Series Analysis: Monthly sales trends over time.

Salesperson Performance: Ranking salespeople within each region.

Dashboard Readiness: A Power BI model built for the report, using the cleaned data as its source.

📂 Repository Contents
Data/Chocolate_Sales.csv: The raw dataset.

Data/Cleaned_Chocolate_Sales.xlsx: The cleaned dataset ready for reporting.

Dashboard/Chocolate_dashboard.pbix: The Power BI report.

Dashboard/Screenshot: Preview image of the dashboard.

Dashboard/Logo: Logo files used in the report.

Description/: Project description decks in Arabic and English.

Python/Python_script.ipynb: The Python notebook kept with the project.

SQL/Query_chocolate_sales.sql: The SQL queries kept with the project.

🚀 Future Enhancements
Incorporating more advanced visualizations using Power BI/Tableau.

Automating the refresh so the report stays in sync with live data sources.

💡 How to use:
Open Data/Cleaned_Chocolate_Sales.xlsx to see the cleaned dataset.

Open Dashboard/Chocolate_dashboard.pbix in Power BI Desktop to explore the report.
