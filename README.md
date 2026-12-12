<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&duration=2600&pause=900&color=E11D48&center=true&vCenter=true&width=760&height=44&lines=Chocolate+Sales+Analysis" alt="Chocolate Sales Analysis" />
</p>

<p align="center">
  An end-to-end analysis of 200,000 chocolate orders: product, market and channel performance, from a messy raw file to a reporting dashboard.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Excel-121828?style=for-the-badge&logo=microsoftexcel&logoColor=e11d48" alt="Excel" />
  <img src="https://img.shields.io/badge/Power_BI-121828?style=for-the-badge&logo=powerbi&logoColor=e11d48" alt="Power BI" />
  <img src="https://img.shields.io/badge/Python-121828?style=for-the-badge&logo=python&logoColor=e11d48" alt="Python" />
  <img src="https://img.shields.io/badge/SQL-121828?style=for-the-badge&logo=microsoftsqlserver&logoColor=e11d48" alt="SQL" />
  <a href="https://almdawyabrahym0-pixel.github.io/Chocolate-Sales-Analysis/"><img src="https://img.shields.io/badge/Live_dashboard-e11d48?style=for-the-badge&logo=githubpages&logoColor=white" alt="Live dashboard" /></a>
</p>

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/Chocolate-Sales-Analysis/"><img src="Dashboard/Screenshot/Dashboard_overview.png" alt="Chocolate sales dashboard overview" width="100%" /></a>
</p>

### What it answers

- **How the business splits by channel.** 200,000 orders in total: Retail 116,505, Wholesale 59,244 and Online 24,251.
- **Which markets matter.** Australia is the largest by order count (92,594), then Brazil (52,960), Germany (25,269), India (17,514) and Japan (11,663).
- **Which product carries the range.** 70% Dark Bar is the most ordered product at 64,800 orders out of 12 products, and the dashboard ranks products by volume and by revenue.
- **What has to be fixed first.** The raw file has missing values in Discount_Pct, Price_per_Box, Marketing_Spend and Amount, plus negative box counts, so cleaning comes before any total is trusted.

### How it was built

`Python/Python_script.ipynb` and Excel clean `Data/Chocolate_Sales.csv` into `Data/Cleaned_Chocolate_Sales.xlsx`, with median imputation for the missing money fields, trimmed and standardised text, and duplicate and illogical rows removed; `SQL/Query_chocolate_sales.sql` holds the revenue, average order value, top-product and salesperson queries; `Dashboard/Chocolate_dashboard.pbix` is the Power BI report, and `Description/` keeps the Arabic and English project decks; `index.html` renders the web dashboard.

<p align="center">
  <a href="https://github.com/almdawyabrahym0-pixel/Chocolate-Sales-Analysis"><img src="https://img.shields.io/badge/Repository-121828?style=for-the-badge&logo=github&logoColor=white" alt="Repository" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/Chocolate-Sales-Analysis/"><img src="https://img.shields.io/badge/Live_dashboard-e11d48?style=for-the-badge&logo=githubpages&logoColor=white" alt="Live dashboard" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/Portfolio/"><img src="https://img.shields.io/badge/Portfolio-0a0d14?style=for-the-badge&logo=googlechrome&logoColor=e11d48" alt="Portfolio" /></a>
</p>
