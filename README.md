# 🎓 Student Performance Predictor

A Machine Learning project that predicts student final grades based on academic and personal factors using Linear Regression. The project includes data preprocessing, exploratory data analysis (EDA), feature engineering, visualization, and model evaluation.

---

# 🚀 Features

* 📂 Real-world CSV dataset
* 🧹 Data preprocessing and cleaning
* 🔄 One Hot Encoding for categorical variables
* 📊 Data visualization using Matplotlib & Seaborn
* 🤖 Linear Regression model
* 📈 Model evaluation using MAE and R² Score
* 🔍 Correlation Heatmap Analysis
* 🎯 Student grade prediction system

---

# 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn

---

# 📁 Dataset

The project uses the Student Performance Dataset containing student academic and social attributes such as:

* Study Time
* Absences
* Failures
* Previous Grades (G1, G2)
* Family & Social Information
* Internet Access
* School Information

Target Variable:

* `G3` → Final Grade

---

# ⚙️ Machine Learning Workflow

1. Load Dataset
2. Data Cleaning
3. Handle Missing Values
4. One Hot Encoding
5. Feature Selection
6. Train/Test Split
7. Train Linear Regression Model
8. Evaluate Model
9. Visualize Data
10. Predict Student Scores

---

# 📊 Exploratory Data Analysis

The project includes:

* Scatter Plots
* Correlation Heatmaps
* Feature Relationship Analysis

Example insights:

* G1 and G2 strongly influence final grades
* Higher failures negatively affect performance
* Study time positively correlates with grades

---

# 📈 Model Performance

Evaluation Metrics Used:

* Mean Absolute Error (MAE)
* R² Score

Example Result:

```python
MAE_SCORE: 1.33
R2_SCORE: 0.78
```

---

# ▶️ How to Run

## Clone Repository

```bash
git clone https://github.com/your-username/student-performance-predictor.git
```

## Install Dependencies

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

## Run Project

```bash
python main.py
```

---

# 📷 Visualizations

The project generates:

* Study Time vs Final Grade plot
* Absence vs Final Grade plot
* Correlation Heatmap

---

# 🔮 Future Improvements

* Decision Tree Regressor
* Random Forest Regressor
* Streamlit Web Application
* Model Saving using Pickle
* Feature Importance Analysis
* Hyperparameter Tuning

---

# 📌 Learning Outcomes

Through this project, I learned:

* Data preprocessing techniques
* Feature engineering
* Exploratory Data Analysis (EDA)
* Regression modeling
* Model evaluation
* Data visualization

---
