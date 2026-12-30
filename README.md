# Customer Shopping Analysis

## Overview

This project analyzes customer shopping behavior using Python, PostgreSQL, and Power BI. The objective is to understand purchasing patterns, customer preferences, spending behavior, and product performance.

The project covers the complete data analytics workflow, from data cleaning and exploratory data analysis (EDA) to SQL analysis, dashboard development, and business reporting.

## Dataset

The dataset contains information about customer shopping behavior, including

- Customer demographics
- Product categories
- Purchase amounts
- Review ratings
- Payment methods
- Discount usage
- Purchase frequency
- Subscription status

## Tools & Technologies

| Tool | Purpose |
|------|---------|
| Python | Data cleaning and analysis |
| Pandas | Data manipulation and preprocessing |
| Matplotlib & Seaborn | Exploratory data visualization |
| PostgreSQL | Data storage and SQL analysis |
| SQLAlchemy | Loading data into PostgreSQL |
| Power BI | Interactive dashboard development |
| Gamma | Presentation creation |
| GitHub | Project documentation and version control |

## Project Workflow

### 1. Data Loading
- Imported the dataset using Pandas.
- Reviewed the dataset structure and data types.

### 2. Exploratory Data Analysis (EDA)
- Examined customer demographics.
- Analyzed spending patterns.
- Compared product categories.
- Explored customer preferences and ratings.

### 3. Data Cleaning
- Handled missing values.
- Standardized column names.
- Created customer age groups.
- Converted purchase frequency into numerical values.
- Removed redundant columns.
- Checked for duplicate records.

### 4. Data Loading into PostgreSQL
- Connected Python to PostgreSQL using SQLAlchemy.
- Loaded the cleaned dataset into a database table.

### 5. SQL Analysis
- Calculated key sales metrics.
- Analyzed category performance.
- Compared spending across customer segments.
- Examined discount usage and payment preferences.

### 6. Power BI Dashboard
- Connected Power BI to PostgreSQL.
- Created KPI cards and interactive visualizations.
- Added filters for customer and product analysis.

### 7. Reporting & Presentation
- Documented key findings in an analytical report.
- Created a presentation using Gamma to communicate insights.

## Dashboard

The Power BI dashboard provides an interactive overview of customer shopping behavior.

### Key Metrics

- Total Sales
- Total Purchases
- Average Purchase Amount
- Average Review Rating

### Visualizations

- Sales by Product Category
- Spending by Age Group
- Payment Method Distribution
- Discount Usage
- Customer Purchase Frequency


## Results

The analysis supports the following business questions

- Which product categories generate the most sales?
- Which customer segments spend the most?
- How does discount usage relate to purchase amounts?
- Which payment methods are most popular?
- How do customer ratings vary across categories?

The findings can support decisions related to customer segmentation, product strategy, and promotional planning.

## How to Run

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Customer-Shopping-Analysis
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install the required libraries manually.

```bash
pip install pandas matplotlib seaborn sqlalchemy psycopg2-binary
```

### 3. Run Data Cleaning

```bash
python data_cleaning_preprocessing.py
```

### 4. Configure PostgreSQL

- Create a PostgreSQL database.
- Update the database connection settings in `data_loading.py`.
- Ensure PostgreSQL is running.

### 5. Load the Data

```bash
python data_loading.py
```

### 6. Run SQL Queries

Open pgAdmin or another PostgreSQL client and execute the queries in `sql/analysis_queries.sql`.

### 7. View the Dashboard

- Open the `.pbix` file in Power BI Desktop.
- Configure the PostgreSQL connection.
- Refresh the data to view the dashboard.

## Key Skills Demonstrated

- Data Cleaning and Preprocessing
- Exploratory Data Analysis
- Python Programming
- SQL Querying
- PostgreSQL Integration
- Data Visualization
- Power BI Dashboard Development
- Business Intelligence
- Analytical Reporting
- Data Storytelling


---

If you found this project useful, consider giving it a star.
