from flask import Flask, render_template, request
import os
import pdfplumber
from engine import compare_resume_with_jd
from datetime import datetime
import csv

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

HISTORY_FILE = "history.csv"

@app.route("/", methods=["GET", "POST"])
def index():
    results = []

    if request.method == "POST":
        jd_text = request.form["jd"]
        files = request.files.getlist("resumes")

        for file in files:
            if file.filename.endswith(".pdf"):
                path = os.path.join(UPLOAD_FOLDER, file.filename)
                file.save(path)

                # Read PDF
                resume_text = ""
                with pdfplumber.open(path) as pdf:
                    for page in pdf.pages:
                        resume_text += page.extract_text() or ""

                score, matched, missing = compare_resume_with_jd(resume_text, jd_text)

                results.append({
                    "name": file.filename,
                    "score": score,
                    "matched": matched,
                    "missing": missing
                })

                # Save to history.csv
                with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow([
                        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        file.filename,
                        score
                    ])

        # Sort by score descending
        results = sorted(results, key=lambda x: x["score"], reverse=True)

    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)
