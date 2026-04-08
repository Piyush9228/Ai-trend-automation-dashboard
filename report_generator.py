from docx import Document
from datetime import datetime
import os
from config import REPORT_TITLE, SAVE_PATH

def create_report(df):
    os.makedirs(SAVE_PATH, exist_ok=True)

    doc = Document()
    doc.add_heading(REPORT_TITLE, 0)

    date = datetime.now().strftime("%Y-%m-%d")
    doc.add_paragraph(f"Date: {date}\n")

    for i, row in df.iterrows():
        doc.add_heading(f"Tweet {i+1}", level=1)
        doc.add_paragraph(f"Original: {row['content']}")
        doc.add_paragraph(f"Summary: {row['summary']}")
        doc.add_paragraph(f"Likes: {row['likes']}")
        doc.add_paragraph("-" * 40)

    file_path = os.path.join(SAVE_PATH, f"report_{date}.docx")
    doc.save(file_path)

    return file_path