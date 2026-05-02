from flask import Flask, request, send_file, render_template, jsonify
import os, io
from PyPDF2 import PdfMerger, PdfReader, PdfWriter
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ─── HOME ───────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")

# ─── MERGE PDFs ─────────────────────────────────────────
@app.route("/merge", methods=["POST"])
def merge_pdfs():
    files = request.files.getlist("files")
    merger = PdfMerger()
    for f in files:
        merger.append(io.BytesIO(f.read()))
    output = io.BytesIO()
    merger.write(output)
    output.seek(0)
    return send_file(output, download_name="merged.pdf", as_attachment=True)

# ─── SPLIT PDF ──────────────────────────────────────────
@app.route("/split", methods=["POST"])
def split_pdf():
    file = request.files["file"]
    reader = PdfReader(io.BytesIO(file.read()))
    writer = PdfWriter()
    writer.add_page(reader.pages[0])   # Example: extract page 1
    output = io.BytesIO()
    writer.write(output)
    output.seek(0)
    return send_file(output, download_name="split.pdf", as_attachment=True)

# ─── COMPRESS PDF ───────────────────────────────────────
@app.route("/compress", methods=["POST"])
def compress_pdf():
    file = request.files["file"]
    reader = PdfReader(io.BytesIO(file.read()))
    writer = PdfWriter()
    for page in reader.pages:
        page.compress_content_streams()
        writer.add_page(page)
    output = io.BytesIO()
    writer.write(output)
    output.seek(0)
    return send_file(output, download_name="compressed.pdf", as_attachment=True)

# ─── IMAGE TO PDF ────────────────────────────────────────
@app.route("/img-to-pdf", methods=["POST"])
def img_to_pdf():
    import img2pdf
    files = request.files.getlist("files")
    images = [f.read() for f in files]
    output = io.BytesIO(img2pdf.convert(images))
    output.seek(0)
    return send_file(output, download_name="converted.pdf", as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
