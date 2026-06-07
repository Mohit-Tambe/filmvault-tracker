import os
import requests
import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment
from flask import Flask, request, jsonify, send_from_directory, send_file
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__, static_folder=".")
CORS(app)

OMDB_API_KEY = "trilogy"  # Free public demo key
EXCEL_FILE = "films.xlsx"


def init_excel():
    """Create Excel file with headers if it doesn't exist."""
    if not os.path.exists(EXCEL_FILE):
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Film Acquisitions"

        headers = [
            "Film Name", "Year", "Language", "Genre", "Director",
            "Cast", "IMDB Rating", "Plot", "Rights Status",
            "Agreement Expiry", "Follow-up Status", "Added On"
        ]

        # Style header row
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col, value=header)
            cell.fill = PatternFill("solid", fgColor="1a1a2e")
            cell.font = Font(color="e8c547", bold=True)
            cell.alignment = Alignment(horizontal="center")
            ws.column_dimensions[cell.column_letter].width = 18

        ws.column_dimensions["F"].width = 30  # Cast
        ws.column_dimensions["H"].width = 40  # Plot

        wb.save(EXCEL_FILE)


def get_all_films():
    """Read all films from Excel."""
    if not os.path.exists(EXCEL_FILE):
        init_excel()
    wb = openpyxl.load_workbook(EXCEL_FILE)
    ws = wb.active
    films = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if row[0]:  # if film name exists
            films.append({
                "name": row[0], "year": row[1], "language": row[2],
                "genre": row[3], "director": row[4], "cast": row[5],
                "rating": row[6], "plot": row[7], "rights_status": row[8],
                "expiry": row[9], "followup": row[10], "added_on": row[11]
            })
    return films


@app.route("/")
def index():
    return send_from_directory(".", "index.html")


@app.route("/search", methods=["GET"])
def search():
    title = request.args.get("title", "").strip()
    if not title:
        return jsonify({"error": "Title is required"}), 400

    print(f">>> Searching OMDB for: {title}")

    try:
        url = f"http://www.omdbapi.com/?t={title}&apikey={OMDB_API_KEY}"
        res = requests.get(url, timeout=10)
        data = res.json()

        print(f">>> OMDB Response: {data.get('Response')}")

        if data.get("Response") == "False":
            return jsonify({"error": data.get("Error", "Movie not found")}), 404

        movie = {
            "name": data.get("Title", ""),
            "year": data.get("Year", ""),
            "language": data.get("Language", ""),
            "genre": data.get("Genre", ""),
            "director": data.get("Director", ""),
            "cast": data.get("Actors", ""),
            "rating": data.get("imdbRating", "N/A"),
            "plot": data.get("Plot", ""),
            "poster": data.get("Poster", ""),
        }
        return jsonify(movie)

    except Exception as e:
        print(f">>> ERROR: {e}")
        return jsonify({"error": str(e)}), 500


@app.route("/save", methods=["POST"])
def save():
    data = request.json
    if not data or not data.get("name"):
        return jsonify({"error": "No film data provided"}), 400

    if not os.path.exists(EXCEL_FILE):
        init_excel()

    wb = openpyxl.load_workbook(EXCEL_FILE)
    ws = wb.active

    # Check if film already exists
    for row in ws.iter_rows(min_row=2, values_only=True):
        if row[0] and row[0].lower() == data["name"].lower():
            return jsonify({"error": "Film already saved!"}), 409

    # Add new row
    new_row = [
        data.get("name", ""),
        data.get("year", ""),
        data.get("language", ""),
        data.get("genre", ""),
        data.get("director", ""),
        data.get("cast", ""),
        data.get("rating", ""),
        data.get("plot", ""),
        data.get("rights_status", "Available"),
        data.get("expiry", ""),
        data.get("followup", "Pending"),
        datetime.now().strftime("%Y-%m-%d"),
    ]
    ws.append(new_row)
    wb.save(EXCEL_FILE)

    print(f">>> Saved: {data.get('name')}")
    return jsonify({"success": True, "message": f"{data['name']} saved to Excel!"})


@app.route("/films", methods=["GET"])
def films():
    return jsonify(get_all_films())


@app.route("/update", methods=["POST"])
def update():
    """Update rights status, expiry, followup for a film."""
    data = request.json
    name = data.get("name", "")

    if not os.path.exists(EXCEL_FILE):
        return jsonify({"error": "No Excel file found"}), 404

    wb = openpyxl.load_workbook(EXCEL_FILE)
    ws = wb.active

    for row in ws.iter_rows(min_row=2):
        if row[0].value and row[0].value.lower() == name.lower():
            if data.get("rights_status"):
                row[8].value = data["rights_status"]
            if data.get("expiry"):
                row[9].value = data["expiry"]
            if data.get("followup"):
                row[10].value = data["followup"]
            wb.save(EXCEL_FILE)
            return jsonify({"success": True})

    return jsonify({"error": "Film not found"}), 404


@app.route("/download", methods=["GET"])
def download():
    if not os.path.exists(EXCEL_FILE):
        return jsonify({"error": "No Excel file yet"}), 404
    return send_file(EXCEL_FILE, as_attachment=True)


if __name__ == "__main__":
    init_excel()
    print("🎬 Film Content Tracker running at http://localhost:5000")
    print("📋 Get free OMDB API key at: https://www.omdbapi.com/apikey.aspx")
    app.run(debug=True, port=5000)
