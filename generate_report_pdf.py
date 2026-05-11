"""
Generate a professional PDF assignment report for ML Assignment 2.
Run: python generate_report_pdf.py
"""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, HRFlowable, Image, PageBreak, PageTemplate,
    Paragraph, Spacer, Table, TableStyle
)
from reportlab.platypus.flowables import KeepTogether

# ── Constants ────────────────────────────────────────────────────────────────
GITHUB_LINK = "https://github.com/Hussain-shahg/ML-Model-Comparison"
OUTPUT_PDF  = Path("results/Assignment2_ML_Report.pdf")
OUTPUT_PDF.parent.mkdir(parents=True, exist_ok=True)

# Colour palette
DARK_BLUE   = colors.HexColor("#1A3557")
MID_BLUE    = colors.HexColor("#2563EB")
LIGHT_BLUE  = colors.HexColor("#DBEAFE")
ACCENT      = colors.HexColor("#10B981")
LIGHT_GRAY  = colors.HexColor("#F3F4F6")
MID_GRAY    = colors.HexColor("#6B7280")
WHITE       = colors.white
BLACK       = colors.black

PAGE_W, PAGE_H = A4
MARGIN = 2.2 * cm

# ── Style sheet ───────────────────────────────────────────────────────────────
styles = getSampleStyleSheet()

def S(name, **kw):
    return ParagraphStyle(name, **kw)

cover_uni    = S("CoverUni",    fontName="Helvetica-Bold", fontSize=11,
                 textColor=MID_GRAY, alignment=TA_CENTER, spaceAfter=4)
cover_title  = S("CoverTitle",  fontName="Helvetica-Bold", fontSize=26,
                 textColor=WHITE, alignment=TA_CENTER, spaceAfter=8, leading=32)
cover_sub    = S("CoverSub",    fontName="Helvetica-Bold", fontSize=17,
                 textColor=LIGHT_BLUE, alignment=TA_CENTER, spaceAfter=6)
cover_detail = S("CoverDetail", fontName="Helvetica",      fontSize=13,
                 textColor=WHITE, alignment=TA_CENTER, spaceAfter=5)
cover_label  = S("CoverLabel",  fontName="Helvetica-Bold", fontSize=11,
                 textColor=LIGHT_BLUE, alignment=TA_CENTER, spaceAfter=2)

h1 = S("H1", fontName="Helvetica-Bold", fontSize=16, textColor=DARK_BLUE,
        spaceBefore=14, spaceAfter=6, borderPadding=(0,0,4,0))
h2 = S("H2", fontName="Helvetica-Bold", fontSize=13, textColor=MID_BLUE,
        spaceBefore=10, spaceAfter=4)
h3 = S("H3", fontName="Helvetica-Bold", fontSize=11, textColor=DARK_BLUE,
        spaceBefore=8, spaceAfter=3)
body = S("Body", fontName="Helvetica", fontSize=10, textColor=BLACK,
         leading=15, spaceAfter=5, alignment=TA_JUSTIFY)
bullet = S("Bullet", fontName="Helvetica", fontSize=10, textColor=BLACK,
           leading=14, spaceAfter=3, leftIndent=14, bulletIndent=4,
           bulletFontName="Helvetica", bulletFontSize=10)
code_s = S("Code", fontName="Courier", fontSize=8.5, textColor=colors.HexColor("#1F2937"),
           backColor=LIGHT_GRAY, leading=12, spaceAfter=4,
           leftIndent=10, rightIndent=10, borderPadding=6)
link_s = S("Link", fontName="Helvetica", fontSize=10, textColor=MID_BLUE,
           alignment=TA_CENTER, spaceAfter=4)
caption = S("Caption", fontName="Helvetica-Oblique", fontSize=9,
            textColor=MID_GRAY, alignment=TA_CENTER, spaceAfter=6)

# ── Page template ─────────────────────────────────────────────────────────────
def on_page(canvas, doc):
    """Header/footer on every content page."""
    canvas.saveState()
    # Top rule
    canvas.setStrokeColor(MID_BLUE)
    canvas.setLineWidth(1.2)
    canvas.line(MARGIN, PAGE_H - 1.3*cm, PAGE_W - MARGIN, PAGE_H - 1.3*cm)
    # Header text
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MID_GRAY)
    canvas.drawString(MARGIN, PAGE_H - 1.1*cm, "ML Assignment 2 — Model Comparison")
    canvas.drawRightString(PAGE_W - MARGIN, PAGE_H - 1.1*cm,
                           "Syed Muhammad Hussain Shah | BSAIM-S23-010")
    # Footer rule
    canvas.setStrokeColor(DARK_BLUE)
    canvas.setLineWidth(0.5)
    canvas.line(MARGIN, 1.4*cm, PAGE_W - MARGIN, 1.4*cm)
    # Page number
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MID_GRAY)
    canvas.drawCentredString(PAGE_W / 2, 1.0*cm, f"Page {doc.page}")
    canvas.restoreState()

def build_doc():
    doc = BaseDocTemplate(
        str(OUTPUT_PDF),
        pagesize=A4,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=2.5*cm, bottomMargin=2.0*cm,
    )
    content_frame = Frame(MARGIN, 2.0*cm, PAGE_W - 2*MARGIN, PAGE_H - 4.5*cm,
                          id="content")
    cover_frame   = Frame(0, 0, PAGE_W, PAGE_H, id="cover")

    doc.addPageTemplates([
        PageTemplate(id="Cover",   frames=[cover_frame]),
        PageTemplate(id="Content", frames=[content_frame], onPage=on_page),
    ])
    return doc

# ── Helper flowables ──────────────────────────────────────────────────────────
def HR(c=DARK_BLUE, w=0.5):
    return HRFlowable(width="100%", thickness=w, color=c, spaceAfter=6, spaceBefore=4)

def Sp(h=0.25):
    return Spacer(1, h*cm)

def P(text, style=body):
    return Paragraph(text, style)

def B(text):
    return Paragraph(f"• {text}", bullet)

def section_title(text):
    return KeepTogether([P(text, h1), HR(MID_BLUE, 1)])

def subsection_title(text):
    return P(text, h2)

def metric_table(data, col_widths=None):
    """Create a styled metrics table. data = [header_row, *rows]."""
    if col_widths is None:
        n = len(data[0])
        col_widths = [(PAGE_W - 2*MARGIN) / n] * n

    tbl = Table(data, colWidths=col_widths, repeatRows=1)
    style = TableStyle([
        # Header
        ("BACKGROUND",  (0,0), (-1,0), DARK_BLUE),
        ("TEXTCOLOR",   (0,0), (-1,0), WHITE),
        ("FONTNAME",    (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE",    (0,0), (-1,0), 10),
        ("ALIGN",       (0,0), (-1,0), "CENTER"),
        ("BOTTOMPADDING",(0,0),(-1,0), 8),
        ("TOPPADDING",  (0,0), (-1,0), 8),
        # Body
        ("FONTNAME",    (0,1), (-1,-1), "Helvetica"),
        ("FONTSIZE",    (0,1), (-1,-1), 9),
        ("ALIGN",       (1,1), (-1,-1), "CENTER"),
        ("ALIGN",       (0,1), (0,-1), "LEFT"),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [WHITE, LIGHT_GRAY]),
        ("BOTTOMPADDING",(0,1),(-1,-1), 6),
        ("TOPPADDING",  (0,1), (-1,-1), 6),
        # Grid
        ("GRID",        (0,0), (-1,-1), 0.4, colors.HexColor("#CBD5E1")),
        ("BOX",         (0,0), (-1,-1), 1,   DARK_BLUE),
        ("LINEBELOW",   (0,0), (-1,0),  1.5, MID_BLUE),
    ])
    tbl.setStyle(style)
    return tbl

# ── Cover page ────────────────────────────────────────────────────────────────
def cover_page():
    """Cover page rendered via canvas drawing in an on_cover callback."""
    from reportlab.platypus import NextPageTemplate

    class CoverPage(Paragraph):
        """A dummy flowable that draws the full cover using canvas operations."""
        def __init__(self):
            super().__init__("", body)

        def wrap(self, availWidth, availHeight):
            return availWidth, availHeight

        def draw(self):
            c = self.canv
            w, h = PAGE_W, PAGE_H

            # Background
            c.setFillColor(DARK_BLUE)
            c.rect(0, 0, w, h, fill=1, stroke=0)

            # Top accent bar
            c.setFillColor(MID_BLUE)
            c.rect(0, h - 1.5*cm, w, 1.5*cm, fill=1, stroke=0)

            # Bottom accent bar
            c.rect(0, 0, w, 1.2*cm, fill=1, stroke=0)

            # University name
            c.setFillColor(colors.HexColor("#93C5FD"))
            c.setFont("Helvetica-Bold", 11)
            c.drawCentredString(w/2, h - 2.4*cm, "VIRTUAL UNIVERSITY OF PAKISTAN")

            # Horizontal rule
            c.setStrokeColor(LIGHT_BLUE)
            c.setLineWidth(0.8)
            c.line(2*cm, h - 2.8*cm, w - 2*cm, h - 2.8*cm)

            # "ML Assignment 2"
            c.setFillColor(LIGHT_BLUE)
            c.setFont("Helvetica-Bold", 16)
            c.drawCentredString(w/2, h - 4.0*cm, "ML Assignment 2")

            # Course
            c.setFont("Helvetica", 13)
            c.drawCentredString(w/2, h - 4.9*cm, "Machine Learning")

            # Main title box background
            c.setFillColor(colors.HexColor("#1E3A5F"))
            c.roundRect(1.5*cm, h - 9.5*cm, w - 3*cm, 3.8*cm, 10, fill=1, stroke=0)

            # Main title
            c.setFillColor(WHITE)
            c.setFont("Helvetica-Bold", 20)
            c.drawCentredString(w/2, h - 7.0*cm, "Model Comparison")
            c.setFont("Helvetica-Bold", 14)
            c.drawCentredString(w/2, h - 7.8*cm, "KNN  |  Decision Tree  |  Naïve Bayes")
            c.setFont("Helvetica", 11)
            c.setFillColor(LIGHT_BLUE)
            c.drawCentredString(w/2, h - 8.7*cm,
                                "Tabular Dataset  +  Image Dataset")

            # Divider
            c.setStrokeColor(LIGHT_BLUE)
            c.setLineWidth(1.0)
            c.line(2*cm, h - 10.2*cm, w - 2*cm, h - 10.2*cm)

            # Student info section
            c.setFillColor(colors.HexColor("#0F2A47"))
            c.roundRect(1.5*cm, h - 15.5*cm, w - 3*cm, 4.8*cm, 8, fill=1, stroke=0)

            c.setFillColor(colors.HexColor("#93C5FD"))
            c.setFont("Helvetica-Bold", 10)
            c.drawCentredString(w/2, h - 11.2*cm, "SUBMITTED BY")

            c.setFillColor(WHITE)
            c.setFont("Helvetica-Bold", 17)
            c.drawCentredString(w/2, h - 12.2*cm, "Syed Muhammad Hussain Shah")

            c.setFillColor(LIGHT_BLUE)
            c.setFont("Helvetica", 13)
            c.drawCentredString(w/2, h - 13.0*cm, "Roll No: BSAIM-S23-010")

            c.setFont("Helvetica", 11)
            c.setFillColor(colors.HexColor("#93C5FD"))
            c.drawCentredString(w/2, h - 13.9*cm, "Date: May 11, 2026")

            # GitHub section
            c.setFillColor(colors.HexColor("#1E3A5F"))
            c.roundRect(1.5*cm, h - 19.0*cm, w - 3*cm, 2.8*cm, 8, fill=1, stroke=0)

            c.setFillColor(colors.HexColor("#93C5FD"))
            c.setFont("Helvetica-Bold", 10)
            c.drawCentredString(w/2, h - 16.6*cm, "GITHUB REPOSITORY")

            c.setFillColor(WHITE)
            c.setFont("Helvetica", 10)
            c.drawCentredString(w/2, h - 17.5*cm, GITHUB_LINK)

            c.setFillColor(colors.HexColor("#93C5FD"))
            c.setFont("Helvetica", 9)
            c.drawCentredString(w/2, h - 18.2*cm,
                                "Source Code  •  Datasets  •  Results")

    story = [CoverPage(), PageBreak()]
    return story

# ── Document content ──────────────────────────────────────────────────────────
def content_story():
    story = []

    # ── 1. Introduction ──────────────────────────────────────────────────────
    story.append(section_title("1. Introduction"))
    story.append(P(
        "This report presents the implementation and comparative analysis of three widely-used "
        "supervised machine learning algorithms — <b>K-Nearest Neighbors (KNN)</b>, "
        "<b>Decision Tree</b>, and <b>Naïve Bayes</b> — applied to two different types of "
        "datasets: a structured tabular CSV dataset and an image dataset. "
        "The objective is to evaluate and contrast the performance of each algorithm "
        "using standard evaluation metrics and to identify the most suitable model for each domain."
    ))
    story.append(P(
        "The project also includes a command-line interface for user interaction and live "
        "prediction, and the full source code is available on GitHub."
    ))
    story.append(Sp())

    # ── 2. Assignment Objectives ──────────────────────────────────────────────
    story.append(section_title("2. Assignment Objectives"))
    for obj in [
        "Implement KNN, Decision Tree, and Naïve Bayes classifiers from scratch (using scikit-learn).",
        "Apply models to both a tabular (CSV) dataset and an image dataset.",
        "Perform data preprocessing and feature engineering where required.",
        "Train all models and evaluate using Accuracy, Precision, Recall, and F1-Score.",
        "Present results in clearly formatted tables and visual summaries.",
        "Build a command-line User Interface (UI) for interaction and prediction.",
        "Upload the complete project to a public GitHub repository.",
    ]:
        story.append(B(obj))
    story.append(Sp())

    # ── 3. Datasets ───────────────────────────────────────────────────────────
    story.append(section_title("3. Datasets Used"))

    story.append(subsection_title("3.1 Tabular Dataset — Mobile Price Classification"))
    story.append(P(
        "Source: <b>Kaggle — Mobile Price Classification</b><br/>"
        "URL: <font color='#2563EB'>https://www.kaggle.com/datasets/iabhishekofficial/mobile-price-classification</font>"
    ))
    story.append(P(
        "This dataset contains 2,000 rows with 20 numeric features describing mobile phone "
        "specifications (battery power, RAM, screen dimensions, camera resolution, etc.). "
        "The target column <code>price_range</code> has four classes (0–3), representing "
        "low, medium, high, and very high price segments."
    ))
    ds1_data = [
        ["Attribute", "Detail"],
        ["Rows",          "2,000"],
        ["Features",      "20 numeric"],
        ["Target",        "price_range (0, 1, 2, 3)"],
        ["Task",          "Multi-class classification"],
        ["Source",        "Kaggle / iabhishekofficial"],
    ]
    story.append(metric_table(ds1_data, [6*cm, 10*cm]))
    story.append(Sp(0.3))

    story.append(subsection_title("3.2 Image Dataset — Intel Image Classification"))
    story.append(P(
        "Source: <b>Kaggle — Intel Image Classification</b><br/>"
        "URL: <font color='#2563EB'>https://www.kaggle.com/datasets/puneet6060/intel-image-classification</font>"
    ))
    story.append(P(
        "This dataset contains ~25,000 natural scene images organised into 6 class folders: "
        "<b>buildings, forest, glacier, mountain, sea, street</b>. "
        "Images are resized to 32×32 pixels and converted to grayscale, then flattened into "
        "1,024-dimensional feature vectors for use with the traditional ML classifiers."
    ))
    ds2_data = [
        ["Attribute", "Detail"],
        ["Total Images",  "~25,000"],
        ["Classes",       "6 (buildings, forest, glacier, mountain, sea, street)"],
        ["Input Format",  "32×32 grayscale → 1024-dim vector"],
        ["Max per class", "300 (used for training)"],
        ["Source",        "Kaggle / puneet6060"],
    ]
    story.append(metric_table(ds2_data, [6*cm, 10*cm]))
    story.append(Sp())

    # ── 4. Methodology ────────────────────────────────────────────────────────
    story.append(section_title("4. Methodology & Preprocessing"))

    story.append(subsection_title("4.1 Tabular Data Pipeline"))
    for step in [
        "<b>Loading:</b> CSV read via pandas with automatic dtype inference.",
        "<b>Feature/Target split:</b> All columns except <code>price_range</code> become features.",
        "<b>Numeric features:</b> Median imputation → StandardScaler normalisation.",
        "<b>Categorical features:</b> Mode imputation → OneHotEncoder.",
        "<b>Train/Test split:</b> 80% train / 20% test, stratified by target class.",
        "<b>Pipeline:</b> ColumnTransformer → Model, using scikit-learn Pipeline.",
    ]:
        story.append(B(step))
    story.append(Sp(0.3))

    story.append(subsection_title("4.2 Image Data Pipeline"))
    for step in [
        "<b>Loading:</b> Images read from class subfolders using Pillow (PIL).",
        "<b>Conversion:</b> Each image converted to grayscale (L mode).",
        "<b>Resizing:</b> All images resized to 32×32 pixels.",
        "<b>Flattening:</b> 32×32 image → 1,024-element float vector, normalised to [0, 1].",
        "<b>Train/Test split:</b> 80% train / 20% test, stratified.",
        "<b>KNN:</b> Additional StandardScaler applied inside pipeline.",
    ]:
        story.append(B(step))
    story.append(Sp())

    # ── 5. Algorithms ─────────────────────────────────────────────────────────
    story.append(section_title("5. Algorithms Overview"))

    algo_data = [
        ["Algorithm", "Key Parameters", "How It Works"],
        ["K-Nearest\nNeighbors (KNN)", "k = 5, distance = Euclidean",
         "Classifies a sample by majority vote of its 5 nearest neighbours in feature space."],
        ["Decision\nTree", "criterion = gini,\nrandom_state = 42",
         "Recursively partitions data using the feature that maximises information gain (Gini)."],
        ["Naïve Bayes\n(Gaussian)", "var_smoothing = 1e-9",
         "Applies Bayes' theorem with Gaussian feature likelihood; assumes feature independence."],
    ]
    story.append(metric_table(algo_data, [3.5*cm, 4.5*cm, 8.2*cm]))
    story.append(Sp())

    # ── 6. Results ────────────────────────────────────────────────────────────
    story.append(section_title("6. Results & Evaluation"))

    story.append(subsection_title("6.1 Evaluation Metrics"))
    story.append(P(
        "All models were evaluated using four standard classification metrics computed with "
        "weighted averaging to account for class imbalance:"
    ))
    metrics_def = [
        ["Metric", "Formula / Description"],
        ["Accuracy",  "Fraction of correctly predicted samples out of total samples."],
        ["Precision", "TP / (TP + FP) — How many predicted positives are actually positive."],
        ["Recall",    "TP / (TP + FN) — How many actual positives were correctly identified."],
        ["F1-Score",  "2 × (Precision × Recall) / (Precision + Recall) — Harmonic mean."],
    ]
    story.append(metric_table(metrics_def, [3.5*cm, 12.7*cm]))
    story.append(Sp(0.3))

    story.append(subsection_title("6.2 Tabular Dataset Results (Mobile Price Classification)"))
    story.append(P(
        "The table below shows the performance of each algorithm on the 20% test split "
        "(400 samples) of the Mobile Price Classification dataset:"
    ))
    tabular_results = [
        ["Model", "Accuracy", "Precision", "Recall", "F1-Score"],
        ["KNN (k=5)",      "50.00%", "52.11%", "50.00%", "50.54%"],
        ["Decision Tree",  "83.00%", "83.19%", "83.00%", "83.02%"],
        ["Naïve Bayes",    "81.00%", "81.13%", "81.00%", "81.05%"],
    ]
    story.append(metric_table(tabular_results))

    # Highlight best
    best_box = Table(
        [[Paragraph(
            "✔ <b>Best Model (Tabular):</b> Decision Tree — Accuracy 83.00%, F1-Score 83.02%",
            ParagraphStyle("best", fontName="Helvetica-Bold", fontSize=10,
                           textColor=colors.HexColor("#065F46"))
        )]],
        colWidths=[PAGE_W - 2*MARGIN]
    )
    best_box.setStyle(TableStyle([
        ("BACKGROUND",   (0,0), (-1,-1), colors.HexColor("#D1FAE5")),
        ("BOX",          (0,0), (-1,-1), 1, ACCENT),
        ("LEFTPADDING",  (0,0), (-1,-1), 10),
        ("TOPPADDING",   (0,0), (-1,-1), 7),
        ("BOTTOMPADDING",(0,0), (-1,-1), 7),
    ]))
    story.append(Sp(0.2))
    story.append(best_box)
    story.append(Sp(0.4))

    story.append(subsection_title("6.3 Image Dataset Results (Intel Image Classification)"))
    story.append(P(
        "Each image was represented as a flattened 1,024-dimensional grayscale pixel vector. "
        "The table below shows test-set performance across all three classifiers:"
    ))
    image_results = [
        ["Model", "Accuracy", "Precision", "Recall", "F1-Score"],
        ["KNN (k=5)",     "35.28%", "46.80%", "35.28%", "31.21%"],
        ["Decision Tree", "31.39%", "31.31%", "31.39%", "31.21%"],
        ["Naïve Bayes",   "37.50%", "35.26%", "37.50%", "34.20%"],
    ]
    story.append(metric_table(image_results))

    best_box2 = Table(
        [[Paragraph(
            "✔ <b>Best Model (Image):</b> Naïve Bayes — Accuracy 37.50%, F1-Score 34.20%",
            ParagraphStyle("best2", fontName="Helvetica-Bold", fontSize=10,
                           textColor=colors.HexColor("#065F46"))
        )]],
        colWidths=[PAGE_W - 2*MARGIN]
    )
    best_box2.setStyle(TableStyle([
        ("BACKGROUND",   (0,0), (-1,-1), colors.HexColor("#D1FAE5")),
        ("BOX",          (0,0), (-1,-1), 1, ACCENT),
        ("LEFTPADDING",  (0,0), (-1,-1), 10),
        ("TOPPADDING",   (0,0), (-1,-1), 7),
        ("BOTTOMPADDING",(0,0), (-1,-1), 7),
    ]))
    story.append(Sp(0.2))
    story.append(best_box2)
    story.append(Sp(0.4))

    story.append(subsection_title("6.4 Consolidated Comparison"))
    all_results = [
        ["Dataset",    "Model",         "Accuracy", "Precision", "Recall", "F1-Score"],
        ["Tabular CSV","KNN",           "50.00%", "52.11%", "50.00%", "50.54%"],
        ["Tabular CSV","Decision Tree", "83.00%", "83.19%", "83.00%", "83.02%"],
        ["Tabular CSV","Naïve Bayes",   "81.00%", "81.13%", "81.00%", "81.05%"],
        ["Image Data", "KNN",           "35.28%", "46.80%", "35.28%", "31.21%"],
        ["Image Data", "Decision Tree", "31.39%", "31.31%", "31.39%", "31.21%"],
        ["Image Data", "Naïve Bayes",   "37.50%", "35.26%", "37.50%", "34.20%"],
    ]
    story.append(metric_table(all_results, [3.2*cm, 3.5*cm, 2.4*cm, 2.4*cm, 2.4*cm, 2.3*cm]))
    story.append(Sp())

    # ── 7. Analysis ───────────────────────────────────────────────────────────
    story.append(section_title("7. Analysis & Discussion"))

    story.append(subsection_title("7.1 Tabular Dataset Analysis"))
    story.append(P(
        "On the Mobile Price Classification dataset, the <b>Decision Tree</b> achieved the "
        "highest accuracy of <b>83%</b>, closely followed by <b>Naïve Bayes at 81%</b>. "
        "<b>KNN performed poorly at 50%</b>, which is likely due to the curse of dimensionality "
        "in a 20-feature space — distance-based methods struggle when features are on very "
        "different scales or when many features are not equally informative."
    ))
    story.append(P(
        "Decision Trees excel at this task because the dataset has clear numeric thresholds "
        "(e.g., RAM > 3000 MB strongly predicts a high price range), and the tree can "
        "discover these boundaries naturally. Naïve Bayes benefits from the largely independent "
        "nature of mobile features."
    ))

    story.append(subsection_title("7.2 Image Dataset Analysis"))
    story.append(P(
        "Image classification using raw pixel flattening is significantly harder for traditional "
        "ML classifiers. All three models performed below 40% on the 6-class Intel dataset, "
        "well above the random baseline of ~16.7% but far below what convolutional neural "
        "networks (CNNs) would achieve."
    ))
    story.append(P(
        "<b>Naïve Bayes</b> surprisingly outperformed both KNN and Decision Tree on images. "
        "This occurs because the Gaussian Naïve Bayes model captures independent pixel "
        "intensity distributions per class, which provides a reasonable approximation for "
        "texture-based differentiation (e.g., forest vs. glacier). "
        "KNN in high-dimensional pixel space suffers from the curse of dimensionality, "
        "and Decision Trees overfit to noisy pixel patterns."
    ))

    story.append(subsection_title("7.3 Key Takeaways"))
    for point in [
        "<b>Decision Tree</b> is the best all-round model for structured tabular data with clear feature boundaries.",
        "<b>Naïve Bayes</b> is surprisingly competitive on both tasks due to its probabilistic nature and robustness.",
        "<b>KNN</b> requires careful feature scaling and performs best in lower-dimensional, well-separated feature spaces.",
        "Raw pixel features are insufficient for high-accuracy image classification; deep learning (CNNs) is the standard approach.",
        "Feature engineering (HOG, LBP, PCA) would significantly improve image classification accuracy for traditional ML.",
    ]:
        story.append(B(point))
    story.append(Sp())

    # ── 8. Implementation ─────────────────────────────────────────────────────
    story.append(section_title("8. Implementation Details"))

    story.append(subsection_title("8.1 Project Structure"))
    story.append(P(
        "The project is structured as a single Python script with a full command-line "
        "interface (CLI) using <code>argparse</code>. All logic is modular."
    ))

    structure_data = [
        ["File / Folder", "Purpose"],
        ["ml_comparative_analysis.py", "Main script — preprocessing, training, evaluation, CLI"],
        ["requirements.txt",           "Python package dependencies"],
        ["datasets/mobile-price-classification/", "Mobile Price CSV dataset"],
        ["datasets/intel-image-classification/",  "Intel image class folders"],
        ["results/metrics.csv",        "Exported numeric results"],
        ["results/comparative_report.md", "Auto-generated Markdown report"],
        ["results/Assignment2_ML_Report.pdf", "This PDF document"],
    ]
    story.append(metric_table(structure_data, [7*cm, 9.2*cm]))
    story.append(Sp(0.3))

    story.append(subsection_title("8.2 Technology Stack"))
    tech_data = [
        ["Library", "Version", "Usage"],
        ["scikit-learn", "≥1.0",   "KNN, Decision Tree, Naïve Bayes, metrics, pipelines"],
        ["pandas",       "≥1.3",   "CSV loading, DataFrame operations"],
        ["numpy",        "≥1.20",  "Array operations, feature vectors"],
        ["Pillow (PIL)", "≥9.0",   "Image loading, resizing, grayscale conversion"],
        ["tabulate",     "≥0.8",   "Markdown table formatting"],
        ["reportlab",    "≥4.0",   "This PDF generation"],
    ]
    story.append(metric_table(tech_data, [4*cm, 2.5*cm, 9.7*cm]))
    story.append(Sp(0.3))

    story.append(subsection_title("8.3 Command-Line User Interface (CLI)"))
    story.append(P(
        "The script provides a full CLI allowing users to run experiments interactively:"
    ))

    cli_examples = [
        ("Run with Kaggle datasets:",
         "python ml_comparative_analysis.py \\\n"
         "  --tabular-csv datasets/mobile-price-classification/train.csv \\\n"
         "  --tabular-target price_range \\\n"
         "  --image-dir datasets/intel-image-classification/seg_train/seg_train"),
        ("Run demo mode (no Kaggle data needed):",
         "python ml_comparative_analysis.py --demo"),
        ("Custom image size and output directory:",
         "python ml_comparative_analysis.py --demo --img-size 64 --output-dir my_results"),
    ]
    for label, cmd in cli_examples:
        story.append(P(f"<b>{label}</b>"))
        story.append(Paragraph(cmd, code_s))
        story.append(Sp(0.1))

    story.append(subsection_title("8.4 Output Files"))
    story.append(P(
        "After each run, the script writes two output files to the <code>results/</code> directory:"
    ))
    for item in [
        "<b>metrics.csv</b> — All metrics for each model × dataset combination in CSV format.",
        "<b>comparative_report.md</b> — Markdown report with tables and best-model highlights.",
    ]:
        story.append(B(item))
    story.append(Sp())

    # ── 9. GitHub ─────────────────────────────────────────────────────────────
    story.append(section_title("9. GitHub Repository"))

    github_tbl = Table(
        [[Paragraph(
            f'<b>Repository URL:</b> <link href="{GITHUB_LINK}">'
            f'<font color="#2563EB">{GITHUB_LINK}</font></link>',
            ParagraphStyle("gh", fontName="Helvetica-Bold", fontSize=11,
                           textColor=DARK_BLUE, alignment=TA_CENTER)
        )]],
        colWidths=[PAGE_W - 2*MARGIN]
    )
    github_tbl.setStyle(TableStyle([
        ("BACKGROUND",   (0,0), (-1,-1), LIGHT_BLUE),
        ("BOX",          (0,0), (-1,-1), 1.5, MID_BLUE),
        ("TOPPADDING",   (0,0), (-1,-1), 12),
        ("BOTTOMPADDING",(0,0), (-1,-1), 12),
    ]))
    story.append(github_tbl)
    story.append(Sp(0.4))
    story.append(P(
        "The repository contains the complete project including the main Python script, "
        "requirements file, README with setup instructions, and result files. "
        "To clone and run:"
    ))
    story.append(Paragraph(
        f"git clone {GITHUB_LINK}\n"
        "cd ML-Model-Comparison\n"
        "pip install -r requirements.txt\n"
        "python ml_comparative_analysis.py --demo",
        code_s
    ))
    story.append(Sp())

    # ── 10. Conclusion ────────────────────────────────────────────────────────
    story.append(section_title("10. Conclusion"))
    story.append(P(
        "This assignment successfully implemented and compared three fundamental supervised "
        "learning algorithms — <b>KNN, Decision Tree, and Naïve Bayes</b> — across two "
        "distinct problem domains."
    ))
    story.append(P(
        "For <b>structured tabular data</b> (Mobile Price Classification), the "
        "<b>Decision Tree</b> achieved the best performance with 83% accuracy, demonstrating "
        "its strength in handling numeric threshold-based classification. Naïve Bayes performed "
        "competitively at 81%, while KNN lagged at 50% due to feature space challenges."
    ))
    story.append(P(
        "For <b>image data</b> (Intel Image Classification), <b>Naïve Bayes</b> emerged as "
        "the best traditional classifier at 37.5% accuracy. While all models performed modestly "
        "on raw pixel data, this exercise highlights the importance of appropriate feature "
        "extraction for visual tasks."
    ))
    story.append(P(
        "The experiment confirms that no single algorithm dominates across all data types, "
        "and careful selection of preprocessing, feature engineering, and model choice is "
        "essential for achieving good predictive performance. Future work could explore "
        "PCA dimensionality reduction for images and ensemble methods for tabular data."
    ))
    story.append(Sp())

    # ── References ────────────────────────────────────────────────────────────
    story.append(section_title("References"))
    refs = [
        "Pedregosa, F. et al. (2011). Scikit-learn: Machine Learning in Python. <i>JMLR</i>, 12, 2825–2830.",
        "Mobile Price Classification Dataset. Kaggle. https://www.kaggle.com/datasets/iabhishekofficial/mobile-price-classification",
        "Intel Image Classification Dataset. Kaggle. https://www.kaggle.com/datasets/puneet6060/intel-image-classification",
        "Mitchell, T. M. (1997). <i>Machine Learning</i>. McGraw-Hill.",
        "Cover, T., & Hart, P. (1967). Nearest neighbor pattern classification. <i>IEEE Trans. Info. Theory</i>, 13(1), 21–27.",
        "Quinlan, J. R. (1986). Induction of decision trees. <i>Machine Learning</i>, 1(1), 81–106.",
        "Zhang, H. (2004). The Optimality of Naïve Bayes. <i>FLAIRS Conference</i>, 562–567.",
    ]
    for i, ref in enumerate(refs, 1):
        story.append(Paragraph(f"[{i}] {ref}",
                               ParagraphStyle("ref", fontName="Helvetica", fontSize=9,
                                              textColor=BLACK, leading=13, spaceAfter=4,
                                              leftIndent=20, firstLineIndent=-20)))
    return story


# ── Main ─────────────────────────────────────────────────────────────────────
def main():
    from reportlab.platypus import NextPageTemplate
    doc = build_doc()
    full_story = cover_page() + [NextPageTemplate("Content")] + content_story()
    doc.build(full_story)
    print(f"PDF generated: {OUTPUT_PDF.resolve()}")


if __name__ == "__main__":
    main()
