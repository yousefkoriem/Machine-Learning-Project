"""Build a clean, colorful 10-slide 16:9 PowerPoint presentation for the PaySim Fraud Detection project."""

from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

PROJECT_ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = PROJECT_ROOT / "reports" / "figures"
OUT_PATH = Path(__file__).resolve().parent / "PaySim_Fraud_Detection_Presentation.pptx"

# Cohesive palette matching the Streamlit app
INDIGO = RGBColor(0x4F, 0x46, 0xE5)
DARK_INDIGO = RGBColor(0x1E, 0x1B, 0x4B)
VIOLET = RGBColor(0x7C, 0x3A, 0xED)
PINK = RGBColor(0xEC, 0x48, 0x99)
EMERALD = RGBColor(0x10, 0xB9, 0x81)
AMBER = RGBColor(0xF5, 0x9E, 0x0B)
ROSE = RGBColor(0xF4, 0x3F, 0x5E)
SLATE_BG = RGBColor(0xF8, 0xFA, 0xFC)
DARK_TEXT = RGBColor(0x0F, 0x17, 0x2A)
MUTED_TEXT = RGBColor(0x47, 0x55, 0x69)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_BORDER = RGBColor(0xE2, 0xE8, 0xF0)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header(slide, title, subtitle="", slide_num=None):
    # Top accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.05))
    bar.fill.solid()
    bar.fill.fore_color.rgb = DARK_INDIGO
    bar.line.fill.background()

    # Thin colorful bottom stripe under header
    stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.05), Inches(13.333), Inches(0.06))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = PINK
    stripe.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.14), Inches(11.6), Inches(0.85))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = "Calibri"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE

    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.name = "Calibri"
        p2.font.size = Pt(13)
        p2.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    if slide_num is not None:
        nb = slide.shapes.add_textbox(Inches(12.2), Inches(0.32), Inches(0.75), Inches(0.4))
        np_ = nb.text_frame.paragraphs[0]
        np_.text = f"{slide_num} / 10"
        np_.alignment = PP_ALIGN.RIGHT
        np_.font.name = "Calibri"
        np_.font.size = Pt(12)
        np_.font.bold = True
        np_.font.color.rgb = RGBColor(0xC7, 0xD2, 0xFE)


def add_kpi_card(slide, left, top, width, height, label, value, accent=INDIGO):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.06
    card.fill.solid()
    card.fill.fore_color.rgb = WHITE
    card.line.color.rgb = LIGHT_BORDER
    card.line.width = Pt(1)

    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.09))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = accent
    top_bar.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.14), Inches(top + 0.18), Inches(width - 0.28), Inches(height - 0.24))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = label
    p1.font.name = "Calibri"
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = MUTED_TEXT

    p2 = tf.add_paragraph()
    p2.text = value
    p2.space_before = Pt(4)
    p2.font.name = "Calibri"
    p2.font.size = Pt(22)
    p2.font.bold = True
    p2.font.color.rgb = DARK_INDIGO


def add_bullet_card(slide, left, top, width, height, heading, bullets, accent=INDIGO):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.06
    card.fill.solid()
    card.fill.fore_color.rgb = WHITE
    card.line.color.rgb = LIGHT_BORDER
    card.line.width = Pt(1)

    left_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(0.09), Inches(height))
    left_bar.fill.solid()
    left_bar.fill.fore_color.rgb = accent
    left_bar.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.24), Inches(top + 0.16), Inches(width - 0.38), Inches(height - 0.28))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.text = heading
    p0.font.name = "Calibri"
    p0.font.size = Pt(16)
    p0.font.bold = True
    p0.font.color.rgb = accent

    for b in bullets:
        p = tf.add_paragraph()
        p.text = f"•  {b}"
        p.space_before = Pt(6)
        p.font.name = "Calibri"
        p.font.size = Pt(13.5)
        p.font.color.rgb = DARK_TEXT


def add_image_fit(slide, img_path: Path, left, top, max_w, max_h):
    with Image.open(img_path) as im:
        iw, ih = im.size
    aspect = iw / ih
    if max_w / max_h > aspect:
        h = max_h
        w = h * aspect
    else:
        w = max_w
        h = w / aspect
    x = left + (max_w - w) / 2
    y = top + (max_h - h) / 2
    slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))


# ==================== SLIDE 1: TITLE ====================
s1 = prs.slides.add_slide(BLANK)
set_bg(s1, DARK_INDIGO)

# Decorative accent stripes
acc1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.28), Inches(7.5))
acc1.fill.solid()
acc1.fill.fore_color.rgb = PINK
acc1.line.fill.background()

acc2 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.28), Inches(0), Inches(0.12), Inches(7.5))
acc2.fill.solid()
acc2.fill.fore_color.rgb = INDIGO
acc2.line.fill.background()

badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(0.95), Inches(5.3), Inches(0.48))
badge.fill.solid()
badge.fill.fore_color.rgb = VIOLET
badge.line.fill.background()
bp = badge.text_frame.paragraphs[0]
bp.text = "RESEARCH  •  MACHINE LEARNING  •  IEEE PAPER  •  STREAMLIT"
bp.alignment = PP_ALIGN.CENTER
bp.font.name = "Calibri"
bp.font.size = Pt(12)
bp.font.bold = True
bp.font.color.rgb = WHITE

tb1 = s1.shapes.add_textbox(Inches(1.0), Inches(1.75), Inches(11.4), Inches(2.5))
tf1 = tb1.text_frame
tf1.word_wrap = True
p = tf1.paragraphs[0]
p.text = "PaySim Financial Fraud Detection"
p.font.name = "Calibri"
p.font.size = Pt(44)
p.font.bold = True
p.font.color.rgb = WHITE

p_sub = tf1.add_paragraph()
p_sub.text = "An Experimental Evaluation of Class Imbalance Handling Techniques Using Tree-Based Ensembles"
p_sub.space_before = Pt(10)
p_sub.font.name = "Calibri"
p_sub.font.size = Pt(21)
p_sub.font.color.rgb = RGBColor(0xC7, 0xD2, 0xFE)

# Team member cards on Title slide
team = [
    ("Yousef Khaled", "ID: 230399", INDIGO),
    ("Ahmed Maher", "ID: 230429", PINK),
    ("Yousef Rady", "ID: 230400", EMERALD),
    ("Ahmed Badawy", "Pre-master", AMBER),
]
for idx, (name, role, col) in enumerate(team):
    x = 1.0 + idx * 2.95
    c = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(5.15), Inches(2.7), Inches(1.25))
    c.fill.solid()
    c.fill.fore_color.rgb = RGBColor(0x31, 0x2E, 0x81)
    c.line.color.rgb = col
    c.line.width = Pt(2)
    t = c.text_frame
    t.word_wrap = True
    tp1 = t.paragraphs[0]
    tp1.text = name
    tp1.alignment = PP_ALIGN.CENTER
    tp1.font.name = "Calibri"
    tp1.font.size = Pt(16)
    tp1.font.bold = True
    tp1.font.color.rgb = WHITE
    tp2 = t.add_paragraph()
    tp2.text = role
    tp2.alignment = PP_ALIGN.CENTER
    tp2.space_before = Pt(4)
    tp2.font.name = "Calibri"
    tp2.font.size = Pt(13)
    tp2.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)

# ==================== SLIDE 2: PROBLEM & OBJECTIVES ====================
s2 = prs.slides.add_slide(BLANK)
set_bg(s2, SLATE_BG)
add_header(s2, "1. Problem Statement & Project Objectives", "Why extreme class imbalance breaks standard accuracy-driven models", 2)

add_kpi_card(s2, 0.6, 1.4, 2.85, 1.25, "TOTAL TRANSACTIONS", "6,362,620", INDIGO)
add_kpi_card(s2, 3.7, 1.4, 2.85, 1.25, "FRAUDULENT CASES", "8,213 (0.129%)", ROSE)
add_kpi_card(s2, 6.8, 1.4, 2.85, 1.25, "IMBALANCE RATIO", "773.7 : 1", AMBER)
add_kpi_card(s2, 9.9, 1.4, 2.85, 1.25, "LEGACY RULE RECALL", "0.19% (16/8,213)", VIOLET)

add_bullet_card(
    s2, 0.6, 3.0, 5.9, 3.9,
    "The Core Challenge",
    [
        "A naive model predicting every transaction as legitimate gets 99.87% accuracy — while catching 0% of fraud.",
        "Accuracy is misleading; minority-focused metrics (PR-AUC, Recall, Precision, F1, FPR) are mandatory.",
        "PaySim simulates fraud cancellation, introducing subtle post-transaction balance leakage if not audited.",
        "Resampled models distort predicted probabilities, requiring calibration and threshold tuning.",
    ],
    ROSE,
)
add_bullet_card(
    s2, 6.85, 3.0, 5.9, 3.9,
    "Four Project Deliverables",
    [
        "Leakage-safe preprocessing & feature engineering on the full 6.36M-row PaySim1 dataset.",
        "Controlled 16-experiment benchmark (E1–E16) across Random Forest, Balanced RF, XGBoost & LightGBM.",
        "Evidence-driven tuning, isotonic calibration, threshold optimization, and SHAP explainability.",
        "Publication-ready IEEE conference paper + live 5-page Streamlit inference application.",
    ],
    EMERALD,
)

# ==================== SLIDE 3: DATASET & EDA ====================
s3 = prs.slides.add_slide(BLANK)
set_bg(s3, SLATE_BG)
add_header(s3, "2. Dataset Overview & Exploratory Findings", "Key behavioral patterns uncovered on PaySim1 (6.36M transactions, 0 NAs, 0 duplicates)", 3)

add_bullet_card(
    s3, 0.6, 1.45, 5.5, 5.45,
    "Verified EDA Insights",
    [
        "100% of fraud occurs exclusively in CASH_OUT (4,116; 0.184%) and TRANSFER (4,097; 0.769%).",
        "CASH_IN, DEBIT, and PAYMENT contain zero fraudulent transactions.",
        "Destination prefix separates Customers (C: all 8,213 frauds) from Merchants (M: 0 frauds).",
        "Origin account IDs (nameOrig) are 99.85% unique — memorizing them causes overfitting.",
        "Fraudulent amounts are ~6x larger at the median ($441K vs. $75K legitimate).",
        "Off-peak night hours (00:00–06:00) exhibit sharply elevated fraud rates.",
    ],
    INDIGO,
)
add_image_fit(s3, FIG_DIR / "04_fraud_by_type.png", 6.35, 1.35, 6.4, 5.65)

# ==================== SLIDE 4: LEAKAGE AUDIT & FEATURE ENGINEERING ====================
s4 = prs.slides.add_slide(BLANK)
set_bg(s4, SLATE_BG)
add_header(s4, "3. Leakage Audit & Pre-Transaction Feature Engineering", "Preventing simulator artifacts so offline scores reflect real-world authorization", 4)

add_bullet_card(
    s4, 0.6, 1.45, 5.65, 2.55,
    "Leakage Columns Dropped",
    [
        "newbalanceOrig & newbalanceDest: Post-settlement; origin emptied in 97.55% of fraud vs. 23.80% legit.",
        "Raw step: Legitimate transactions stop at step 718 while steps 719–743 are 100% fraud.",
        "isFlaggedFraud (legacy rule) & raw account IDs (nameOrig, nameDest).",
    ],
    ROSE,
)
add_bullet_card(
    s4, 0.6, 4.2, 5.65, 2.75,
    "18 Leakage-Safe Features Engineered",
    [
        "Ratios: amount/(oldbalanceOrg+1), amount/(oldbalanceDest+1), log1p(amount).",
        "Risk flags: amount_exceeds_oldbalanceOrg, orig_balance_zero, dest_balance_zero, dest_is_merchant.",
        "Cyclical time: hour_of_day, hour_sin, hour_cos + one-hot transaction type (float32/int8).",
    ],
    EMERALD,
)
add_image_fit(s4, FIG_DIR / "04_balance_leakage_indicators.png", 6.45, 1.45, 6.3, 5.5)

# ==================== SLIDE 5: EXPERIMENTAL DESIGN ====================
s5 = prs.slides.add_slide(BLANK)
set_bg(s5, SLATE_BG)
add_header(s5, "4. Controlled Experimental Design (E1–E16)", "Stratified 80/20 split (untouched test set) + 5-fold CV with strict in-fold resampling", 5)

add_bullet_card(
    s5, 0.6, 1.4, 12.15, 1.55,
    "Methodological Safeguards",
    [
        "80% Train (5,090,096 rows) / 20% Untouched Test (1,272,524 rows) preserving exact 0.1291% fraud rate.",
        "All resampling (RUS 1:1, ROS 10:1, SMOTE 10:1) runs strictly inside CV training folds via imblearn.pipeline.Pipeline.",
    ],
    VIOLET,
)

# Symmetric matrix table
rows, cols = 4, 7
tbl_shape = s5.shapes.add_table(rows, cols, Inches(0.6), Inches(3.25), Inches(12.15), Inches(3.3))
tbl = tbl_shape.table
headers = ["Model Family", "Baseline", "Native Weighting", "RUS (1:1)", "ROS (10:1)", "SMOTE (10:1)", "Built-in Balanced"]
data = [
    ["Random Forest", "E1", "E2 (balanced)", "E3", "E4", "E5", "E6 (Balanced RF)"],
    ["XGBoost (hist)", "E7", "E8 (spw ≈ 774)", "E9", "E10 ★ Winner", "E11", "—"],
    ["LightGBM", "E12", "E13 (balanced)", "E14", "E15", "E16", "—"],
]
for j, h in enumerate(headers):
    cell = tbl.cell(0, j)
    cell.fill.solid()
    cell.fill.fore_color.rgb = DARK_INDIGO
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = cell.text_frame.paragraphs[0]
    p.text = h
    p.alignment = PP_ALIGN.CENTER
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = WHITE

for i, row in enumerate(data, start=1):
    for j, val in enumerate(row):
        cell = tbl.cell(i, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(0xEE, 0xF2, 0xFF) if "Winner" in val else (WHITE if i % 2 == 1 else RGBColor(0xF1, 0xF5, 0xF9))
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = val
        p.alignment = PP_ALIGN.CENTER
        p.font.name = "Calibri"
        p.font.size = Pt(13)
        p.font.bold = (j == 0 or "Winner" in val)
        p.font.color.rgb = INDIGO if "Winner" in val else DARK_TEXT

# ==================== SLIDE 6: 5-FOLD CV RESULTS ====================
s6 = prs.slides.add_slide(BLANK)
set_bg(s6, SLATE_BG)
add_header(s6, "5. Five-Fold Cross-Validation Results (E1–E16)", "XGBoost + ROS (E10) ranked #1 in PR-AUC while training 7.5x faster than Random Forest", 6)

add_bullet_card(
    s6, 0.6, 1.4, 5.2, 5.55,
    "Key Experimental Findings",
    [
        "Winner: E10 (XGBoost + ROS) — PR-AUC 0.9973 ± 0.0010, ROC-AUC 0.9996, F1 0.9938 in 54.7s/fold.",
        "Runner-up: E11 (XGBoost + SMOTE) — PR-AUC 0.9973, highest untuned F1 (0.9947) in 55.1s/fold.",
        "RF Family: E5 (RF+SMOTE) & E2 (RF+Weight) led at 0.9969 PR-AUC, but took 196–346s/fold.",
        "Balanced RF (E6) & RUS (E3/E9/E14): ultra-fast (1.6–49s) & peak recall (99.6–99.7%), but low default precision (0.62–0.70).",
        "LightGBM Instability: E12/E13/E16 had high variance under 774:1 skew, while E15 (LightGBM+ROS) stabilized at 0.9968 in 30.6s.",
    ],
    INDIGO,
)
add_image_fit(s6, FIG_DIR / "10_model_metrics_comparison.png", 6.0, 1.3, 6.8, 5.8)

# ==================== SLIDE 7: TUNING, CALIBRATION & THRESHOLD ====================
s7 = prs.slides.add_slide(BLANK)
set_bg(s7, SLATE_BG)
add_header(s7, "6. Tuning, Probability Calibration & Thresholding", "Transforming raw oversampled scores into calibrated real-world fraud risk", 7)

add_bullet_card(
    s7, 0.6, 1.4, 5.7, 2.55,
    "Hyperparameter Tuning & Calibration",
    [
        "RandomizedSearchCV improved E10 CV PR-AUC to 0.9976 (max_depth=4, n_estimators=250, lr=0.05) in 46.9s/fold.",
        "Isotonic calibration cut Brier Score 6.2x (4.62e-5 → 7.44e-6) and Log Loss 4.8x (3.75e-4 → 7.88e-5).",
    ],
    VIOLET,
)
add_bullet_card(
    s7, 0.6, 4.15, 5.7, 2.75,
    "Decision Threshold Optimization",
    [
        "Swept thresholds 0.01 → 0.99 strictly on validation folds (X_test untouched).",
        "Optimal F1 cutoff = 0.33 (vs. default 0.50).",
        "Improves fraud capture while maintaining an ultra-low false positive rate for operations teams.",
    ],
    EMERALD,
)
add_image_fit(s7, FIG_DIR / "12_threshold_optimization.png", 6.5, 1.35, 6.25, 5.65)

# ==================== SLIDE 8: FINAL TEST SET RESULTS ====================
s8 = prs.slides.add_slide(BLANK)
set_bg(s8, SLATE_BG)
add_header(s8, "7. Final Untouched 20% Test Set Evaluation", "Tuned & Isotonic-Calibrated E10 (XGBoost + ROS) evaluated once on 1,272,524 transactions", 8)

add_kpi_card(s8, 0.6, 1.35, 2.25, 1.15, "TEST PR-AUC", "0.9986", INDIGO)
add_kpi_card(s8, 3.05, 1.35, 2.25, 1.15, "TEST F1-SCORE", "0.9979", EMERALD)
add_kpi_card(s8, 5.5, 1.35, 2.25, 1.15, "RECALL", "99.70%", PINK)
add_kpi_card(s8, 7.95, 1.35, 2.25, 1.15, "PRECISION", "99.88%", VIOLET)
add_kpi_card(s8, 10.4, 1.35, 2.35, 1.15, "ERRORS (FP / FN)", "2  /  5", AMBER)

add_bullet_card(
    s8, 0.6, 2.75, 4.9, 4.2,
    "Operational Impact (Thr = 0.33)",
    [
        "Detected 1,638 out of 1,643 real fraud cases (only 5 missed).",
        "Only 2 false alarms out of 1,270,881 legitimate transactions (FPR = 1.57 × 10⁻⁶).",
        "Compared to default 0.50 (1 FP / 7 FN), threshold 0.33 caught 2 additional frauds for just 1 extra alert.",
        "Test Brier Score = 5.60 × 10⁻⁶ confirms well-calibrated probabilities.",
    ],
    EMERALD,
)
add_image_fit(s8, FIG_DIR / "14_final_test_evaluation.png", 5.75, 2.65, 7.0, 4.45)

# ==================== SLIDE 9: EXPLAINABILITY ====================
s9 = prs.slides.add_slide(BLANK)
set_bg(s9, SLATE_BG)
add_header(s9, "8. Explainability — SHAP & Permutation Importance", "Verifying that predictions rely on legitimate pre-transaction behavioral signals", 9)

add_bullet_card(
    s9, 0.6, 1.45, 5.3, 5.45,
    "Top Fraud Risk Drivers",
    [
        "amount_to_oldbalanceOrg_ratio: #1 permutation PR-AUC drop (0.7410) — draining an account strongly signals fraud.",
        "amount_exceeds_oldbalanceOrg: #1 built-in importance (0.2940), #2 permutation drop (0.6994).",
        "dest_balance_zero (0.1045) & type_TRANSFER (0.0861): mule-account and high-risk transfer patterns.",
        "dest_is_merchant: cleanly separates zero-risk merchant payments from customer transfers.",
        "Confirms zero reliance on leaked post-settlement balances or raw account IDs.",
    ],
    PINK,
)
add_image_fit(s9, FIG_DIR / "13_shap_beeswarm.png", 6.1, 1.35, 6.65, 5.65)

# ==================== SLIDE 10: STREAMLIT & CONCLUSION ====================
s10 = prs.slides.add_slide(BLANK)
set_bg(s10, SLATE_BG)
add_header(s10, "9. Interactive Streamlit App & Conclusion", "Bridging scientific rigor with real-time operational fraud screening", 10)

add_bullet_card(
    s10, 0.6, 1.45, 5.9, 5.45,
    "5-Page Streamlit Inference Application",
    [
        "Dashboard: Deployed model card, held-out test KPIs & live session inference counters.",
        "Single Prediction: Calibrated probability gauge, adjustable threshold, domain risk alerts & live local SHAP chart.",
        "Batch Prediction: Upload CSV or 1-click 1,000-row PaySim sample batch (verified 100% match) + CSV export.",
        "Analytics: Interactive Plotly E1–E16 benchmarks, efficiency scatter, threshold trade-offs & 27-figure gallery.",
        "Explainability: Global permutation/tree importance & interactive per-transaction SHAP explorer.",
    ],
    INDIGO,
)
add_bullet_card(
    s10, 6.85, 1.45, 5.9, 5.45,
    "Conclusions & Future Work",
    [
        "Leakage prevention (dropping post-transaction balances & raw step) is essential for realistic PaySim benchmarks.",
        "Tuned XGBoost + ROS with isotonic calibration & threshold 0.33 achieved 0.9986 PR-AUC and 99.70% recall on 1.27M test rows.",
        "All code, 14-section notebook, IEEE PDF paper, and Git LFS model artifacts are fully reproducible.",
        "Future Work: Out-of-time temporal splits, dollar-weighted cost thresholds, SMOTENC, and streaming drift monitoring.",
    ],
    EMERALD,
)

OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
prs.save(str(OUT_PATH))
print(f"Saved presentation: {OUT_PATH} ({OUT_PATH.stat().st_size / (1024*1024):.2f} MB, {len(prs.slides)} slides)")
