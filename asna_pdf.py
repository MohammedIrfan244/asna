from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4

# Output file
file_path = "/mnt/data/SCATTER_PLOT_PROJECT.pdf"

doc = SimpleDocTemplate(file_path, pagesize=A4)
styles = getSampleStyleSheet()

styles.add(
    ParagraphStyle(
        name="CenterTitle",
        parent=styles["Title"],
        alignment=1
    )
)

story = []

# Title
story.append(Paragraph(
    "SCATTER PLOT VISUALIZATION USING MATPLOTLIB",
    styles["CenterTitle"]
))
story.append(Spacer(1, 20))

# Introduction
story.append(Paragraph("INTRODUCTION", styles["Heading2"]))
story.append(Paragraph(
    "A scatter plot is a graphical technique used to represent the "
    "relationship between two numerical variables. Each point on the graph "
    "represents a pair of values. Scatter plots are useful for identifying "
    "correlation, patterns, and outliers in data.",
    styles["Normal"]
))
story.append(Spacer(1, 12))

# Uses
story.append(Paragraph("USES OF SCATTER PLOTS", styles["Heading2"]))
story.append(Paragraph(
    "• To analyze the relationship between two variables<br/>"
    "• To identify trends and correlations<br/>"
    "• To detect outliers in datasets<br/>"
    "• To visualize real-world data effectively",
    styles["Normal"]
))
story.append(Spacer(1, 12))

# Advantages
story.append(Paragraph("ADVANTAGES", styles["Heading2"]))
story.append(Paragraph(
    "• Simple and easy to interpret<br/>"
    "• Clearly shows correlation<br/>"
    "• Useful in statistics and research<br/>"
    "• Works well with numerical data",
    styles["Normal"]
))
story.append(Spacer(1, 12))

# Disadvantages
story.append(Paragraph("DISADVANTAGES", styles["Heading2"]))
story.append(Paragraph(
    "• Exact values are not shown<br/>"
    "• Too many points can cause clutter<br/>"
    "• Interpretation may vary",
    styles["Normal"]
))
story.append(PageBreak())

# Scatter plots in Python
story.append(Paragraph("SCATTER PLOTS IN PYTHON", styles["Heading2"]))
story.append(Paragraph(
    "In Python, scatter plots are created using the Matplotlib library. "
    "The plt.scatter() function is used to plot data points on an X-Y graph.",
    styles["Normal"]
))
story.append(Spacer(1, 12))

# Type 1
story.append(Paragraph("1. BASIC SCATTER PLOT", styles["Heading3"]))
story.append(Paragraph(
    "A basic scatter plot shows the direct relationship between two sets "
    "of numerical values.",
    styles["Normal"]
))
story.append(Spacer(1, 8))
story.append(Image("images/image_1.png", width=320, height=220))
story.append(Spacer(1, 16))

# Type 2
story.append(Paragraph("2. SCATTER PLOT WITH RANDOM DATA", styles["Heading3"]))
story.append(Paragraph(
    "Random scatter plots are used to demonstrate datasets with no "
    "specific correlation.",
    styles["Normal"]
))
story.append(Spacer(1, 8))
story.append(Image("images/image_2.png", width=320, height=220))
story.append(Spacer(1, 16))

# Type 3
story.append(Paragraph("3. POSITIVE CORRELATION", styles["Heading3"]))
story.append(Paragraph(
    "When data points increase from left to right, it indicates a "
    "positive correlation between variables.",
    styles["Normal"]
))
story.append(Spacer(1, 8))
story.append(Image("images/image_3.png", width=320, height=220))
story.append(Spacer(1, 16))

# Type 4
story.append(Paragraph("4. CUSTOMIZED SCATTER PLOT", styles["Heading3"]))
story.append(Paragraph(
    "Scatter plots can be customized using colors, marker sizes, labels, "
    "and titles for better visualization.",
    styles["Normal"]
))
story.append(Spacer(1, 8))
story.append(Image("images/image_4.png", width=320, height=220))
story.append(Spacer(1, 16))

# Conclusion
story.append(Paragraph("CONCLUSION", styles["Heading2"]))
story.append(Paragraph(
    "Scatter plots are powerful tools for visualizing relationships between "
    "numerical variables. Using Python and Matplotlib, scatter plots can be "
    "created and customized easily, making them suitable for academic and "
    "real-world data analysis.",
    styles["Normal"]
))

doc.build(story)

print("PDF created successfully.")
