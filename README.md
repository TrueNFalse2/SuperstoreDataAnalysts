
This project analyzes the well-known Superstore dataset from Kaggle — real sales data from a U.S. retail chain containing thousands of records with customer information, products, regions, profits, discounts, and more.

Our goal:
➡️ Derive business insights, uncover hidden patterns, and apply advanced data science techniques like pivot tables, clustering, regression, and classification using Python — to better understand the business and support smarter data-driven decisions.

🔧 Technologies & Tools Used
Python (Pandas, NumPy, Matplotlib, Seaborn)

Scikit-learn (Regression, KMeans, DecisionTree, RandomForest, XGBoost)

Neural Networks (Keras / TensorFlow)

Jupyter Notebooks

Kaggle Superstore Dataset

🗂️ Project Workflow
📌 EX2 - Initial Data Exploration
Previewed first & last rows

Checked column types, missing values, and summary statistics
📍 Findings: No missing values, ~10,000 rows, large variance in profits and discounts.

🧪 EX3 - Data Contamination
Simulated real-world issues by:

Inserting ~200 missing values

Duplicating ~5% of rows

Mixing wrong data types
✅ Saved as Dirty_SuperStore.csv

🧼 EX4 - Data Cleaning
Removed duplicates

Fixed wrong data types and values

Removed nonsensical rows
✅ Cleaned file: Clean_data.csv

📊 EX5 & EX6 - Pivot Tables & Visualizations
1. Average Profit by Category & Subcategory
→ Copiers were the most profitable. Tables & Bookcases showed losses.

2. Profit & Sales by Subcategory and Segment
→ Business & Government clients were most profitable. Private clients bought more, but weren’t always profitable.

3. Quantity Sold by Region & Category
→ California dominated in all categories, especially Office Supplies.

📈 EX7 - Clustering (K-Means)
Used Elbow Method to select K=4.

Cluster 1: High discounts, negative profit → unprofitable

Cluster 2: High profit, low discount → ideal clients

✅ Helped distinguish customer patterns and value groups.

📉 EX8 - Linear Regression
Explored relation between Sales and Profit
✅ Positive correlation, but weak. High sales sometimes led to losses due to discounts or product type.

🌳 EX9 - Classification (Customer Type)
Models:

Decision Tree (Gini & Entropy)

Random Forest

XGBoost

Evaluation Tools:

Confusion Matrix

AUC score

Findings:

Sales and Profit are key predictors

Confusion matrix shows good detection of Consumers, but some confusion between Corporate & Home Office

All models scored ~0.50 AUC → only slightly better than random guessing

🧠 Neural Networks (Bonus)
Tried basic ANN → ~52% accuracy, not significantly better than other models.

✅ Key Insights
Copiers are highly profitable; Tables and Bookcases may need reevaluation.

Business and government segments yield better profits.

California is a leading sales region.

High discounts often reduce profitability, even when sales are high.

Machine Learning models struggled to accurately predict customer segments — showing the complexity of real-world data.

📌 Conclusion
This project covered the entire data science pipeline — from raw data inspection and cleaning to advanced analysis and modeling. We demonstrated how Python tools can help extract business insights and highlighted the challenges of customer segmentation and prediction in real datasets.

Even though models didn't reach high accuracy, the process deepened our understanding of real-world data handling, machine learning limitations, and the importance of contextual analysis.

