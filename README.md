# PaySim Financial Fraud Detection

<p align="left">
  <a href="https://machine-learning-project-cs-t1.streamlit.app/"><img src="https://img.shields.io/badge/Live_App-Streamlit-ff4b4b?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Streamlit App" /></a>
  <a href="https://yousefkoriem.github.io/Machine-Learning-Project/"><img src="https://img.shields.io/badge/Project_Pages-GitHub_Pages-222222?style=for-the-badge&logo=githubpages&logoColor=38bdf8" alt="GitHub Pages" /></a>
  <a href="reports/paper/PaySim_Fraud_Detection_IEEE.pdf"><img src="https://img.shields.io/badge/Paper-IEEE_PDF-00629b?style=for-the-badge&logo=ieee&logoColor=white" alt="IEEE Paper PDF" /></a>
  <img src="https://img.shields.io/badge/XGBoost_%7C_LightGBM-Tabular_ML-4f46e5?style=for-the-badge" alt="XGBoost & LightGBM" />
  <img src="https://img.shields.io/badge/SHAP-Explainable_AI-ec4899?style=for-the-badge" alt="SHAP" />
  <a href="https://github.com/yousefkoriem/Machine-Learning-Project/blob/master/LICENSE"><img src="https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge" alt="MIT License" /></a>
</p>

An end-to-end **financial fraud detection** research and inference platform built on the **PaySim1** mobile money dataset. It evaluates **16 controlled experiments** across four model families and multiple class-imbalance handling techniques, pairs the evidence-selected calibrated **XGBoost + Random Oversampling** pipeline with **SHAP** explainability, and serves real-time and batch scoring in a 5-page **Streamlit** web application.

---

## Final Held-Out 20% Test Results

Selected pipeline: **`E10: XGBoost + ROS`** (Tuned, **Isotonic** calibration, **18 leakage-free engineered features**).

| Threshold Policy | Threshold | PR-AUC | ROC-AUC | Precision | Recall | F1-Score | FPR | TN | FP | FN | TP |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Default | 0.50 | 0.9986 | 0.9996 | 0.9994 | 0.9957 | 0.9976 | 7.9×10⁻⁷ | 1,270,880 | 1 | 7 | 1,636 |
| **Optimal F1** | **0.33** | **0.9986** | **0.9996** | **0.9988** | **0.9970** | **0.9979** | **1.6×10⁻⁶** | **1,270,879** | **2** | **5** | **1,638** |

---

## Top 5-Fold Cross-Validation Experiments (16 Total)

| Experiment | Model Family | Imbalance Strategy | CV PR-AUC | CV ROC-AUC | CV Precision | CV Recall | CV F1 |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **E10: XGBoost + ROS** | XGBoost | Random Oversampling | **0.9973** | **0.9996** | 0.9921 | 0.9954 | 0.9938 |
| **E11: XGBoost + SMOTE** | XGBoost | SMOTE | 0.9973 | 0.9996 | 0.9950 | 0.9945 | **0.9947** |
| **E5: RF + SMOTE** | Random Forest | SMOTE | 0.9969 | 0.9993 | 0.9857 | 0.9951 | 0.9904 |
| **E2: RF + Class Weight** | Random Forest | Class Weighting | 0.9969 | 0.9988 | 0.9755 | 0.9953 | 0.9853 |
| **E15: LightGBM + ROS** | LightGBM | Random Oversampling | 0.9968 | 0.9994 | 0.9917 | 0.9948 | 0.9932 |
| **E1: RF (None)** | Random Forest | None | 0.9966 | 0.9994 | 0.9971 | 0.9916 | 0.9944 |
| **E6: Balanced RF** | Balanced RF | Built-in Undersampling | 0.9965 | 0.9994 | 0.7048 | 0.9963 | 0.8254 |

### Key Evaluation Figures

![Model Metrics Comparison](reports/figures/10_model_metrics_comparison.png)

![Precision-Recall and ROC Curves](reports/figures/10_pr_roc_curves.png)

---

## Interactive 5-Page Streamlit Application

Try the live app at **[machine-learning-project-cs-t1.streamlit.app](https://machine-learning-project-cs-t1.streamlit.app/)**:

1. **Dashboard:** Deployed model card, held-out test KPIs, threshold comparison table, and live session counters.
2. **Single Prediction:** Score an individual transaction with a calibrated risk gauge, 5 domain risk indicators, and local SHAP drivers.
3. **Batch Prediction:** Upload a CSV (or load the 1,000-row stratified test batch), inspect distributions, and download scored predictions.
4. **Analytics:** Interactive Plotly comparisons across all 16 experiments, efficiency scatter, threshold trade-offs, and publication figure gallery.
5. **Explainability:** Global built-in & permutation feature importance plus per-transaction SHAP explanations.

---

## Engineered Features (18 Leakage-Free Inputs)

Raw post-transaction balance columns (`newbalanceOrig`, `newbalanceDest`) are excluded to prevent target leakage. Engineered signals include:

- **Transaction & Temporal:** `amount`, `log_amount`, `oldbalanceOrg`, `oldbalanceDest`, `dest_is_merchant`, `hour_of_day`, `hour_sin`, `hour_cos`
- **Balance & Ratio Signals:** `amount_to_oldbalanceOrg_ratio`, `amount_to_oldbalanceDest_ratio`, `orig_balance_zero`, `dest_balance_zero`, `amount_exceeds_oldbalanceOrg`
- **One-Hot Transaction Types:** `type_CASH_IN`, `type_CASH_OUT`, `type_DEBIT`, `type_PAYMENT`, `type_TRANSFER`

---

## Repository Structure

```text
Machine-Learning-Project/
├── app/
│   ├── streamlit_app.py          # App entrypoint & artifact readiness overview
│   ├── config.py                 # Environment-backed configuration
│   ├── pages/                    # 1_Dashboard → 5_Explainability
│   └── utils/                    # Theme, preprocessing, charts, SHAP & loader
├── data/
│   ├── raw/download_dataset.py   # Kaggle PaySim1 download helper
│   └── processed/                # sample_transactions.csv (1,000-row demo batch)
├── models/artifacts/             # Final model, SHAP explainer & metadata (Git LFS)
├── notebooks/
│   └── PaySim_Fraud_Detection.ipynb  # Full reproducible pipeline (16 experiments)
├── reports/
│   ├── figures/                  # EDA, imbalance, ROC/PR & tuning figures
│   ├── paper/                    # IEEE paper LaTeX source & compiled PDF
│   ├── presentation/             # Slide deck (PPTX & PDF)
│   └── tables/                   # CV, tuning, calibration & held-out test CSVs
├── pyproject.toml                # uv dependency specification
└── requirements.txt              # pip / Streamlit Cloud dependencies
```

---

## Running Locally

```bash
# Clone with Git LFS artifacts
git clone https://github.com/yousefkoriem/Machine-Learning-Project.git
cd Machine-Learning-Project
git lfs pull

# Install dependencies (uv recommended)
uv sync
# Or with pip:
pip install -r requirements.txt

# Launch the Streamlit app
streamlit run app/streamlit_app.py
```

---

## Research Team

| Name | Role / ID |
| :--- | :---: |
| **Yousef Khaled** | `230399` |
| **Ahmed Maher** | `230429` |
| **Yousef Rady** | `230400` |
| **Ahmed Badawy** | Pre-master |

## License

This project is licensed under the [MIT License](https://github.com/yousefkoriem/Machine-Learning-Project/blob/master/LICENSE).
