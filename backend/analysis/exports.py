from io import BytesIO

from docx import Document
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def analysis_to_pdf(analysis):
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    y = height - 48

    def line(text, size=10):
        nonlocal y
        if y < 60:
            pdf.showPage()
            y = height - 48
        pdf.setFont("Helvetica", size)
        pdf.drawString(48, y, str(text)[:105])
        y -= 16

    line("Resume JD Matcher Export", 15)
    line(f"Score: {analysis.match_score}%")
    line(f"Role: {analysis.job_description.role}")
    line(f"Company: {analysis.job_description.company}")
    line("")
    line("Rewritten Bullets", 12)
    for rewrite in analysis.bullet_rewrites.all():
        line(f"Original: {rewrite.original}")
        line(f"Rewritten: {rewrite.rewritten}")
        line(f"Why: {rewrite.explanation}")
        line("")
    pdf.save()
    buffer.seek(0)
    return buffer


def analysis_to_docx(analysis):
    document = Document()
    document.add_heading("Resume JD Matcher Export", 0)
    document.add_paragraph(f"Score: {analysis.match_score}%")
    document.add_paragraph(f"Role: {analysis.job_description.role}")
    document.add_paragraph(f"Company: {analysis.job_description.company}")
    document.add_heading("Rewritten Bullets", level=1)
    for rewrite in analysis.bullet_rewrites.all():
        document.add_paragraph(f"Original: {rewrite.original}", style="List Bullet")
        document.add_paragraph(f"Rewritten: {rewrite.rewritten}")
        document.add_paragraph(f"Why: {rewrite.explanation}")
    buffer = BytesIO()
    document.save(buffer)
    buffer.seek(0)
    return buffer
