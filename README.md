# Customer Retention Intelligence – Customer Churn Prediction

An end-to-end machine learning project for predicting customer churn in the telecommunications industry using predictive analytics and an interactive Streamlit application.

## Project Overview

Customer churn is a significant business challenge for telecommunications companies. Identifying customers who are likely to discontinue their services enables businesses to develop targeted retention strategies, improve customer satisfaction and reduce potential revenue loss.

This project develops a machine learning classification system to identify customers at risk of churn using historical customer behaviour and service usage data.

## Project Objectives

- Analyse customer behaviour and churn patterns.
- Perform data quality assessment and exploratory data analysis.
- Develop and compare machine learning classification models.
- Select the best-performing model using validation metrics.
- Identify important features associated with customer churn.
- Develop an interactive Streamlit prediction application.
- Provide actionable insights to support customer retention strategies.

## Dataset

The project uses the Iranian Churn Dataset from the UCI Machine Learning Repository.

| Attribute | Description |
|---|---|
| Dataset | Iranian Churn Dataset |
| Source | UCI Machine Learning Repository |
| Records | 3,150 |
| Domain | Telecommunications |
| Target variable | Churn |
| Problem type | Binary classification |

**Dataset link:** https://doi.org/10.24432/C5JW3Z

The dataset contains customer-related information, including call failures, complaints, subscription length, service usage, customer status and customer value.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data analysis and manipulation |
| NumPy | Numerical computation |
| Matplotlib | Data visualisation |
| Scikit-learn | Machine learning |
| Joblib | Model serialisation |
| Streamlit | Web application |
| Google Colab | Model development |
| GitHub | Version control |

## Project Workflow

1. Data collection
2. Data quality assessment
3. Exploratory data analysis
4. Data preprocessing
5. Stratified data splitting
6. Baseline model development
7. Machine learning experimentation
8. Best model selection
9. Model evaluation
10. Feature importance analysis
11. Model serialisation
12. Streamlit application development

## System Architecture

Dataset → Data Preprocessing → Exploratory Data Analysis → Model Training → Model Selection → Model Evaluation → Saved Model → Streamlit Application → Churn Prediction

## Model Evaluation

The classification models are evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- Average precision
- Confusion matrix

The best model is selected using validation performance and evaluated on an independent test dataset.

Actual performance metrics are generated when the notebook is executed.

## Repository Structure

```
Customer-Churn-Prediction/
│
├── Customer_Churn_Prediction.ipynb
├── churn_model.joblib
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Execution

### Step 1: Download the Repository

Download the repository as a ZIP file from GitHub and extract it to your local computer.

### Step 2: Train the Model

Open `Customer_Churn_Prediction.ipynb` in Google Colab or Jupyter Notebook and execute all cells.

The notebook generates the following files:

- `churn_model.joblib`
- `app.py`
- `requirements.txt`

Place these files in the same project directory.

### Step 3: Install Dependencies

Open Command Prompt in the project directory and execute:

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
python -m streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

## Streamlit Application

The interactive application enables users to:

- Enter customer information.
- Generate a customer churn score.
- Identify customers flagged for retention review.
- View the selected machine learning model.
- Support customer retention decisions.

The application provides decision-support estimates rather than guaranteed outcomes.

## Business Applications

- Customer retention management
- Customer risk identification
- Targeted retention campaigns
- Customer service improvement
- Marketing resource allocation
- Revenue loss prevention

## Project Limitations

- The dataset represents a single telecommunications provider.
- Model performance may differ across organisations.
- Prediction scores require calibration before interpretation as individual churn probabilities.
- Further validation is necessary before production deployment.

## Future Enhancements

- Advanced hyperparameter optimisation
- SHAP-based model explainability
- Probability calibration
- Real-time customer data integration
- Automated model retraining
- Cloud deployment
- Customer retention analytics dashboard

## Conclusion

This project demonstrates an end-to-end machine learning workflow for customer churn prediction, combining data analytics, predictive modelling, model evaluation and interactive application development.

The proposed system provides a foundation for data-driven customer retention strategies in the telecommunications industry.

## References

- UCI Machine Learning Repository: https://doi.org/10.24432/C5JW3Z
- Scikit-learn: https://scikit-learn.org/
- Streamlit: https://streamlit.io/
- Pandas: https://pandas.pydata.org/



---

Developed as an end-to-end applied machine learning portfolio project.
