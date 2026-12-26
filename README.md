# Food Delivery ETA Estimator

**Applied Data Mining Assignment | Track C: Regression**

**Live Application:** https://food-delivery-eta-dappfparombq4rtwtgwnxpg.streamlit.app/

This web application estimates food delivery time and issues a warning when an order is likely to exceed the service level limit.

## Application Inputs
- Distance, preparation time, traffic level and weather
- Courier experience, time of day and vehicle type
- SLA limit (default: 60 minutes)

## Model Summary
- **Dataset:** Food Delivery Time Prediction (Kaggle), 1,000 records
- **Models compared:** Linear, Ridge, Lasso and Random Forest Regression
- **Selected model:** Ridge Regression, which performed almost identically to Linear Regression
- **Data split:** 80% training and 20% testing (`random_state = 76`)
- **Mean absolute error:** approximately 6 minutes on test data

## Executive Business Memo

**To:** Operations Management  
**Subject:** Delivery Time Estimation and Delay Warnings

**Business Problem:** Customers require realistic arrival times, and staff need early notice of potential delays.

**Recommended Use:** Staff should enter the order details and select **Predict**. When a delay warning appears, they should inform the customer and prioritise the order.

**Test Scenarios**

| Order | Conditions | Estimated Time | Actual Time | Delay Warning |
|---|---|---|---|---|
| 1 | 17 km, snowy, low traffic | 88 minutes | 97 minutes | Yes (correct) |
| 2 | 4 km, snowy, medium traffic | 50 minutes | 50 minutes | No (correct) |
| 3 | 18.6 km, clear, low traffic | 66 minutes | 69 minutes | Yes (correct) |

**Business Value:** Early intervention may reduce refunds and complaints and improve customer retention.

**Limitations:** A small number of orders took 30 to 50 minutes longer than estimated, so some delays may not be flagged.

**Recommendation:** Conduct a small trial on current orders before full implementation.
