# Zippto | Night Owl Analytics

### An End-to-End Data Analytics Case Study

## Project Overview

Zippto is a 10-minute grocery delivery platform that launched midnight-to-4 AM delivery operations across Bengaluru, Mumbai, Gurugram and Hyderabad.

This project investigates whether night-time delivery operations are financially sustainable and whether free delivery incentives improve customer ordering behaviour.

The analysis focuses on operational performance, unit economics, customer retention and A/B testing to develop data-driven business recommendations.

## Business Problem

Zippto's CFO believes that night-time operations are burning cash, while the Growth team believes they help build customer habits.

The objective is to evaluate both perspectives using historical order data and an experiment comparing free-delivery customers with a control group.

## Tools & Technologies

- **Python:** Data cleaning, preprocessing and exploratory data analysis
- **Pandas & NumPy:** Data manipulation and analysis
- **Matplotlib & Seaborn:** Data visualization
- **Power BI:** Interactive dashboard development
- **SQL:** Analytical query practice
- **Git & GitHub:** Version control and project management

## Project Workflow

1. **Data Understanding:** Examined orders, customers, stores, riders and experiment datasets.
2. **Data Cleaning:** Removed duplicate orders, standardized city names, normalized timestamps, excluded test orders and separated refunds.
3. **Exploratory Data Analysis:** Analysed order trends, AOV, delivery performance, refunds and customer repeat behaviour.
4. **Unit Economics:** Calculated contribution margin after accounting for revenue, rider costs, packaging costs and night store costs.
5. **A/B Testing:** Compared free-delivery and control groups using statistical tests and confidence intervals.
6. **Dashboard Development:** Built an interactive Power BI dashboard to communicate business performance.
7. **Business Recommendations:** Evaluated the financial sustainability of night operations and free-delivery incentives.

## Key Findings

| Metric | Result |
|---|---:|
| Cleaned delivered orders | 316,981 |
| Delivered orders since launch | 173,726 |
| Night order share | 16.89% |
| Day AOV | ₹575.30 |
| Night AOV | ₹475.08 |
| Day contribution/order | +₹97.17 |
| Night contribution/order | -₹21.52 |
| Night repeat rate | 85.72% |
| Day refund rate | 1.81% |
| Night refund rate | 2.72% |

### City-Level Insights

- Hyderabad recorded the lowest night contribution margin per order at approximately -₹52.14.
- Gurugram recorded the largest total night contribution loss.
- Bengaluru performed comparatively better, with night contribution close to break-even.

### A/B Testing Insights

The free-delivery experiment showed:

- 14.85% higher night orders per assigned customer in the treatment group.
- No statistically significant improvement in night conversion.
- No meaningful improvement in average order value.
- Lower contribution per assigned customer in the free-delivery group.

## Business Recommendation

The analysis suggests that Zippto should avoid a blanket free-delivery strategy for night-time orders.

Instead, the business should consider targeted incentives, minimum-order thresholds and city-level operational optimization.

Night operations may have strong customer-retention potential, but their unit economics need improvement before expansion.

## Interactive Power BI Dashboard

The project includes a two-page Power BI dashboard:

1. **Executive Overview:** Key performance indicators and weekly order trends.
2. **City & Unit Economics:** City-level contribution, night versus day performance, hourly trends, delivery performance and refunds.

Dashboard file: `dashboard/Zippto_Night_Owl_Dashboard.pbix`

### Dashboard Preview

#### 1. Executive Overview

![Executive Overview](dashboard/screenshots/01-executive-overview.png)

#### 2. City & Unit Economics

![City & Unit Economics](dashboard/screenshots/02-city-unit-economics.png)

## Project Structure

```text
Zippto_Night_Owl_Analytics/
│
├── dashboard/
│   └── Zippto_Night_Owl_Dashboard.pbix
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── notebooks/
│   └── 01_data_understanding.ipynb
│
├── reports/
│   ├── dashboard_orders.csv
│   ├── experiment_financial_summary.csv
│   ├── experiment_order_summary.csv
│   ├── experiment_weekly_summary.csv
│   └── final_analysis_report.md
│
├── .gitignore
└── README.md
```

## How to Run the Project

1. Clone this repository:

```bash
git clone https://github.com/devanshkhurana28-lab/Zippto-Night-Owl-Analytics.git
```

2. Navigate to the project directory:

```bash
cd Zippto-Night-Owl-Analytics
```

3. Create and activate a virtual environment:

```bash
python -m venv .venv
```

4. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn jupyter
```

5. Download and extract the original dataset into `data/raw/`.

Dataset download: [Zippto Night Owl Dataset](https://d2ufls9ug2ki79.cloudfront.net/uploaded/1797833337810-zippto-night_owl_v1.1.zip)

6. Open the notebook:

```bash
jupyter notebook notebooks/01_data_understanding.ipynb
```

7. Open the Power BI file from the `dashboard/` directory to explore the dashboard.

## Important Notes

- Raw and cleaned datasets are excluded from this GitHub repository.
- Download the original dataset separately before running the notebook.
- The analysis uses the business definitions and cost assumptions provided in the project brief.
- Contribution margin represents the specified operating costs, not the company's complete net profit.

## Author

**Devansh Khurana**

GitHub: [devanshkhurana28-lab](https://github.com/devanshkhurana28-lab)