import pandas as pd
from fpdf import FPDF
from pathlib import Path
from .core import logger


def csv_to_excel(csv_path: Path, output_path: Path):
    df = pd.read_csv(csv_path)
    df.to_excel(output_path, index=False)
    logger.info(f"Converted {csv_path.name} → {output_path.name}")


def excel_to_csv(excel_path: Path, output_path: Path):
    df = pd.read_excel(excel_path)
    df.to_csv(output_path, index=False)
    logger.info(f"Converted {excel_path.name} → {output_path.name}")


def csv_to_pdf(csv_path: Path, output_path: Path):
    df = pd.read_csv(csv_path)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    # Header
    for col in df.columns:
        pdf.cell(40, 10, str(col), 1)
    pdf.ln()

    # Rows
    for _, row in df.iterrows():
        for item in row:
            pdf.cell(40, 10, str(item)[:30], 1)
        pdf.ln()

    pdf.output(str(output_path))
    logger.info(f"CSV → PDF: {output_path}")