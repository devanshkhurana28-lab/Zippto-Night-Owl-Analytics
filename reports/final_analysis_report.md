## Zippto Night Owl Analytics

1. Project Overview

## Business Problem

Zippto functions as a rapid 10-minute grocery delivery service with operational presence across Bengaluru, Mumbai, Gurugram, and Hyderabad.

On 28 September 2026, the company launched a delivery service operating between midnight and 4:00 AM, offering a waiver on delivery charges to a cohort of customers selected at random.

The primary aim of this initiative is to assess whether implementing night-time delivery mechanisms yields sustainable commercial value or, conversely, precipitates incremental operational deficits.

## Project Objectives

- Analyse customer ordering behaviour during night and day.
- Assess the efficacy of nocturnal logistics operations alongside their underlying unit economics.
- Assess the influence of complimentary shipping by conducting a controlled customer experiment.
- Pinpoint the specific urban centers and corresponding eras characterized by inadequate contribution margins.
- Provide data-driven recommendations to management.

2. Executive Summary

While the analysis confirms that night deliveries foster substantial customer engagement, they presently operate at a financial loss.

Key findings:

1. Of all orders delivered since the service's inception, 16.89% were fulfilled during the nocturnal window between midnight and 4:00 AM.
2. Of the clientele that initiated at least one nocturnal purchase, 85.72% proceeded to place two or more such orders, underscoring a robust trend in customer retention within this specific transactional channel.
3. Delivery performance: Night on-time delivery was 80.31%, compared with 66.58% during the day.
4. Unit economics: Night delivery generated an average contribution margin of -â¹21.52 per order, compared with â¹97.17 during the day.
5. The refund rate for nighttime transactions stood at 2.72%, a figure notably higher than the 1.81% observed during daytime operations.
6. The initiative offering free delivery resulted in a 14.85% rise in nightly orders attributed to each assigned customer, yet concurrently diminished the contribution margin per such customer by roughly ₹19.17.

## Initial Business Recommendation

Zippto ought to refrain from instituting a universal free delivery program for nocturnal orders.
Instead, the management team must scrutinize municipal-level operational expenditures and evaluate the implementation of targeted incentives, minimum order thresholds, and enhancements to nighttime unit economics prior to any expansion of the service.


## 3. Data Cleaning and Quality Assessment

## 3.1 Dataset Overview

The project used multiple datasets covering orders, customers, stores, riders, experiment assignments and operating costs.

| Dataset | Records |
|---|---:|
| Orders (raw) | 340,249 |
| Customers | 42,000 |
| Stores | 28 |
| Riders | 240 |
| Experiment assignments | 42,000 |
| Rider costs | 24 |

## 3.2 Data Quality Issues and Fixes

**1. Duplicate Order Records**

- Raw order records: 340,249
- Duplicate order occurrences removed: 3,702
- Records after deduplication: 336,547
- Duplicate order IDs remaining: 0

Deduplication was performed using `order_id`. Where an order appeared in both source systems, the app record was prioritised after confirming that the business information and normalized timestamps were consistent.

2. Inconsistent City Names

The dataset contained multiple spellings and abbreviations for the same cities.

Examples:
- Bombay and mumbai → Mumbai
- Bangalore, bengaluru and BLR → Bengaluru
- Gurgaon and gurugram → Gurugram
- Hyd and hyderabad → Hyderabad

All city names were standardized into four consistent city values.

3. Mixed Time Zones

Two timestamp conventions were present:
- App records: IST
- Legacy POS records: UTC

There were 102,224 UTC records and 238,025 IST records in the raw dataset.

UTC timestamps were converted to Asia/Kolkata (IST) before conducting time-based analysis.

4. Test Orders

- Test records after deduplication: 900
- Records retained after removing test orders: 335,647

All records marked `is_test = True` were excluded from business analysis.

5. Missing Delivery Times

The dataset contained 18,921 missing `delivered_minutes` values:
- Refunded: 10,128
- Cancelled: 8,793

These values were not replaced with zero or averages because the corresponding records did not represent completed deliveries.

6. Refund Records

Refunds were stored as separate negative-GMV records with order IDs ending in `-R`.

- Refund records after cleaning: 10,005
- Negative-GMV refunds: 10,005
- Positive-GMV refunds: 0
- Zero-GMV refunds: 0

All refund records were matched to their original delivered orders. Refunds were linked using the original order ID and attributed to the original order's date and time period.

## 3.3 Final Cleaned Dataset

| Status | Records |
|---|---:|
| Delivered | 316,981 |
| Refunded | 10,005 |
| Cancelled | 8,661 |
| Total | 335,647 |

Only delivered orders were used for order-level performance and unit-economics calculations. Refund records were retained separately for net GMV and refund-rate calculations.

## 3.4 Data Quality Conclusion

The cleaning process standardized identifiers, cities and timestamps, removed duplicate and test records, and preserved refunds as separate financial adjustments. These steps established a consistent dataset for the business analysis.


## 4. Business Questions and Analytical Findings

## Q1. How many delivered orders were recorded after cleaning?

Answer: 316,981 delivered orders.

After removing duplicate records and test orders, 316,981 records had the status `DELIVERED`.

## Q2. What was the net GMV by city since launch?

Net GMV = Delivered GMV + Negative Refund GMV.

| Rank | City | Net GMV |
|---|---|---:|
| 1 | Bengaluru | ₹32,123,771.74 |
| 2 | Mumbai | ₹29,164,027.49 |
| 3 | Gurugram | ₹17,017,372.66 |
| 4 | Hyderabad | ₹16,815,852.52 |

Finding: Bengaluru generated the highest net GMV, followed by Mumbai.

## Q3. What percentage of delivered orders occurred during night hours?

Night orders were defined as orders placed between 00:00 and 04:00 IST.

- Total delivered orders since launch: 173,726
- Night orders: 29,343
- Day orders: 144,383

Night Order Share = (29,343 / 173,726) × 100

Answer: 16.89%

Finding: Night delivery represents a meaningful share of delivered orders.

## Q4. What was the average order value during Night and Day?

AOV = Total GMV / Number of Delivered Orders

| Period | Average Order Value |
|---|---:|
| Day | ₹575.30 |
| Night | ₹475.08 |

Finding: Night AOV was approximately ₹100.22 lower than Day AOV.

## Q5. What percentage of orders were delivered on time?

An order was considered on time when:

Delivered Minutes ≤ Promised Minutes

| Period | On-Time Orders | Total Orders | On-Time % |
|---|---:|---:|---:|
| Day | 96,136 | 144,383 | 66.58% |
| Night | 23,566 | 29,343 | 80.31% |

Finding: Night deliveries had better on-time performance by approximately 13.73 percentage points.

## Q6. What was the contribution margin per order during Night and Day?

Net Revenue = 22% × (GMV − Discount) + Delivery Fee

Contribution Margin = Net Revenue − Rider Cost − Packaging Cost − Night Store Cost Allocation

| Metric | Day | Night |
|---|---:|---:|
| Contribution Margin / Order | ₹97.17 | -₹21.52 |
| Total Orders | 144,383 | 29,343 |

Night store operating costs were ₹2,300 per night per enabled store and were allocated across the corresponding store-night orders.

The complete store-night calendar contained 896 store-nights, with total operating costs of ₹20,60,800.

Finding: Day orders generated positive contribution, while night orders lost approximately ₹21.52 per order.

## Q7. Which city had the lowest contribution margin per night order?

| City | Night Orders | Contribution / Night Order |
|---|---:|---:|
| Hyderabad | 5,061 | -₹52.14 |
| Gurugram | 5,239 | -₹50.65 |
| Mumbai | 8,973 | -₹9.41 |
| Bengaluru | 10,070 | -₹1.77 |

Answer: Hyderabad.

Finding: Hyderabad had the lowest contribution margin per night order. Gurugram had the largest total night contribution loss.

## Q8. What was the night repeat rate?

Night repeat rate = Customers with 2 or more night orders / Customers with at least 1 night order × 100

- Customers with at least one night order: 8,968
- Customers with two or more night orders: 7,687

Answer: 85.72%.

Finding: A large proportion of night customers placed multiple night orders, indicating strong repeat behaviour. This does not independently establish that the launch caused the repeat behaviour.

## Q9. What was the refund rate during Night and Day?

Refund Rate = Absolute Refunded GMV / Delivered GMV × 100

| Period | Refunded GMV | Delivered GMV | Refund Rate |
|---|---:|---:|---:|
| Day | ₹15,03,782.75 | ₹8,30,63,651.18 | 1.81% |
| Night | ₹3,78,998.28 | ₹1,39,40,154.26 | 2.72% |

Finding: Night orders had a refund rate approximately 0.91 percentage points higher than Day orders.

## Q10. How many duplicate order rows were removed?

- Original raw records: 340,249
- Records after deduplication: 336,547
- Duplicate order occurrences removed: 3,702

Answer: 3,702 rows removed.

Note: 1,133 were exact full-row duplicates. The larger figure of 3,702 represents all extra order-ID occurrences removed during deduplication.

## Q11. How many raw records contained UTC timestamps?

| Source System | Timestamp Convention | Records |
|---|---|---:|
| Legacy POS | UTC | 102,224 |
| App | IST | 238,025 |
| Total | | 340,249 |

Answer: 102,224 raw records contained UTC timestamps.

Approximately 30.04% of raw records required UTC-to-IST conversion.

## Q12. Did free delivery increase night orders per assigned customer?

The experiment compared two randomly assigned customer groups:

- Control: Customers paid the regular delivery fee.
- Free Delivery: Customers received free delivery.

## Experiment Results

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned Users | 20,902 | 21,098 |
| Customers with Night Orders | 4,426 | 4,542 |
| Total Night Orders | 13,589 | 15,754 |
| Night Orders per Assigned User | 0.6501 | 0.7467 |
| Night Conversion Rate | 21.18% | 21.53% |

Night Order Lift:

((0.7467 − 0.6501) / 0.6501) × 100

Answer: Approximately 14.85% increase in night orders per assigned customer.

However, the difference in night conversion rate was not statistically significant (p-value ≈ 0.377).

### Financial Impact

| Metric | Control | Free Delivery |
|---|---:|---:|
| Net Revenue | ₹17,25,602.99 | ₹16,10,978.58 |
| Total Contribution | -₹1,12,991.48 | -₹5,18,521.94 |
| Contribution per Assigned User | -₹5.41 | -₹24.58 |
| Contribution per Night Order | -₹8.31 | -₹32.91 |

The free-delivery group generated approximately ₹19.17 less contribution per assigned customer.

The difference was statistically significant (p-value approximately 4.88 × 10⁻¹⁷⁴).

### Experiment Conclusion

Free delivery increased night-order frequency, but the additional orders did not compensate for the lost delivery fees and associated costs.

Therefore, the experiment indicates that blanket free delivery is not financially attractive under the current cost structure.

## 4.1 Overall Findings

The analysis reveals three important patterns:

1. Night delivery has strong customer engagement and repeat behaviour.
2. Night delivery performs better on on-time delivery but has lower AOV and higher refund rates.
3. Night delivery is currently contribution-negative, and blanket free delivery makes its unit economics worse.


## 5. Experiment Methodology and Statistical Analysis

## 5.1 Experiment Design

Zippto randomly assigned 42,000 customers into two groups on 28 September 2026.

| Group | Assigned Customers |
|---|---:|
| Control | 20,902 |
| Free Delivery | 21,098 |
| Total | 42,000 |

The control group paid the regular delivery fee, while the treatment group received free delivery.

The primary objective was to measure whether removing delivery fees increased night-time ordering behaviour.

## 5.2 Randomization Validation

Before evaluating the experiment, customer allocation was checked for balance.

City distribution was similar across both groups:

| City | Control | Free Delivery |
|---|---:|---:|
| Bengaluru | 34.06% | 34.39% |
| Gurugram | 18.17% | 17.67% |
| Hyderabad | 17.85% | 17.67% |
| Mumbai | 29.92% | 30.27% |

Customer signup dates were also reasonably balanced.

No duplicate customer assignments were found.

These checks provide supporting evidence that the groups were reasonably comparable, although they do not prove balance on every possible characteristic.

## 5.3 Primary Experiment Metrics

The primary metric was night orders per assigned customer.

| Metric | Control | Free Delivery |
|---|---:|---:|
| Night Orders per Assigned Customer | 0.6501 | 0.7467 |
| Night Conversion Rate | 21.18% | 21.53% |

The free-delivery group showed approximately 14.85% higher night-order frequency.

The difference in conversion rate was not statistically significant (p ≈ 0.377).

However, night orders per assigned customer were significantly higher in the treatment group.

- Difference: +0.0966 orders per assigned customer.
- 95% confidence interval: +0.067 to +0.1262.
- p-value: approximately 1.66 × 10⁻¹⁰.

## 5.4 Financial Impact

Although free delivery increased ordering frequency, it reduced contribution.

| Metric | Control | Free Delivery |
|---|---:|---:|
| Contribution per Assigned Customer | -₹5.41 | -₹24.58 |
| Contribution per Night Order | -₹8.31 | -₹32.91 |

The estimated treatment effect on contribution per assigned customer was -₹19.17.

- 95% confidence interval: approximately -₹20.50 to -₹17.84.
- p-value: approximately 4.88 × 10⁻¹⁷⁴.

This provides strong statistical evidence that the treatment group had lower contribution under the observed cost structure.

## 5.5 AOV Analysis

| Metric | Control | Free Delivery |
|---|---:|---:|
| Average Order Value | ₹474.34 | ₹473.89 |

The AOV difference was not statistically significant (p ≈ 0.884).

This suggests that free delivery increased ordering frequency without meaningfully increasing average basket value.

## 5.6 Weekly Experiment Behaviour

The treatment group's ordering advantage declined over the experiment period.

| Week Starting | Orders/User Lift |
|---|---:|
| 28 September | +36.57% |
| 5 October | +27.19% |
| 12 October | +12.05% |
| 19 October | +14.42% |
| 26 October | +10.19% |
| 2 November | +12.51% |
| 9 November | +7.47% |
| 16 November | -0.03% |

The initial increase was strongest during the first two weeks and approached zero in the final week.

This pattern is consistent with a possible novelty effect, but weekly descriptive trends alone cannot establish why the lift declined.

## 5.7 Statistical and Methodological Limitations

- Randomization checks covered selected customer characteristics, not every possible confounder.


## 6. CFO Recommendation Memo

To: Chief Financial Officer, Zippto  
From: Data Analytics Team  
Subject: Financial Viability of Midnight-to-4 AM Delivery

## 6.1 Executive Decision

**Recommendation: Continue evaluating night delivery, but do not expand blanket free delivery or scale the current night model without improving its unit economics.**

The analysis shows that night delivery attracts repeat customers and provides better delivery timeliness. However, its current contribution margin is negative.

## 6.2 Three Key Pieces of Evidence

**1. Night Delivery Has Strong Customer Engagement**

- 16.89% of delivered orders since launch occurred during night hours.
- 85.72% of night customers placed at least two night orders.

This indicates meaningful repeat behaviour and potential demand for the service.

**2. Night Delivery Is Not Financially Sustainable Yet**

- Day contribution per order: +₹97.17.
- Night contribution per order: -₹21.52.
- Hyderabad has the lowest night contribution per order at -₹52.14.

Night delivery needs improvements in operating efficiency and cost recovery.

**3. Free Delivery Increases Orders but Reduces Contribution**

- Night orders per assigned customer increased by approximately 14.85%.
- Contribution per assigned customer decreased by approximately ₹19.17 compared with control.
- Average order value did not show a meaningful improvement.

The experiment suggests that blanket free delivery creates additional financial pressure.

## 6.3 Recommended Business Actions

**1. Avoid Blanket Free Delivery**

Retain delivery fees for night orders until a targeted incentive can demonstrate positive incremental contribution.

**2. Introduce Targeted Incentives**

Test minimum basket-value thresholds and selective customer incentives rather than offering free delivery to every customer.

**3. Improve City-Level Economics**

Investigate Hyderabad and Gurugram first because they have the weakest night contribution per order.

**4. Optimize Night Operations**

Review rider allocation, store utilization, order density and delivery costs during midnight-to-4 AM operations.

**5. Monitor Performance Weekly**

Track night contribution per order, repeat rate, refund rate, AOV, on-time delivery and incremental contribution from promotions.

## 6.4 Risks and Considerations

- Repeat behaviour does not prove that night delivery caused long-term customer retention.
- The experiment covers a limited period and may not capture long-term behaviour.
- Store and rider cost allocation assumptions should be validated against actual operating expenses.
- Better on-time delivery does not automatically translate into higher profitability.

## 6.5 Final Conclusion

Night delivery has demonstrated customer demand and repeat usage, but the current operating model is not contribution-positive.

Zippto should retain a controlled night-delivery operation while testing targeted pricing, incentives and operational improvements. Expansion should be based on sustained positive contribution rather than order growth alone.


## 7. AI Usage and Human Verification

## 7.1 Where AI Helped

AI assistance was used during the project for:

- Understanding the business problem and translating it into analytical tasks.
- Planning the data-cleaning workflow.
- Assisting with Python and Pandas operations.
- Developing SQL and DAX calculations.
- Explaining statistical tests and confidence intervals.
- Structuring the analytical report and business recommendations.

## 7.2 How AI Outputs Were Verified

AI-generated suggestions and calculations were not accepted without verification.

Verification included:

- Comparing raw and cleaned record counts.
- Checking duplicate order IDs after deduplication.
- Validating city standardization and timestamp conversion.
- Matching every refund record to its original delivered order.
- Reconciling total allocated night store costs with the expected operating cost.
- Comparing Power BI metrics with Python analysis.
- Checking experiment calculations using customer-level data.

## 7.3 Example of a Potentially Incorrect AI Conclusion

A simple comparison might suggest that night delivery is successful because night orders have a higher on-time delivery percentage than day orders.

However, this conclusion would ignore the financial performance of night delivery.

The analysis showed:

- Night on-time delivery: 80.31%.
- Day on-time delivery: 66.58%.
- Night contribution per order: -₹21.52.
- Day contribution per order: +₹97.17.

Therefore, better delivery performance does not necessarily mean better business performance.

Another important verification was distinguishing the 1,133 exact duplicate rows from the 3,702 duplicate order-ID occurrences removed during deduplication.

## 7.4 Human Judgment

Business definitions, data assumptions, financial calculations and statistical interpretations were reviewed rather than accepted solely from AI-generated suggestions.

The final recommendation was based on verified analytical results, not AI-generated opinions.