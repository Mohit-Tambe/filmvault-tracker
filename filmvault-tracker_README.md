# 🎬 FilmVault — Film Content Acquisition Tracker
A full-stack web app to search, track, and manage film content for acquisition teams. Built with Python (Flask), OMDB API, and Excel automation — directly inspired by real content acquisition workflows in the OTT/media industry.
![Python](https://img.shields.io/badge/Python-3.8+-blue) ![Flask](https://img.shields.io/badge/Flask-3.1-green) ![Excel](https://img.shields.io/badge/Excel-openpyxl-green) ![Free](https://img.shields.io/badge/API-Free-brightgreen)
---
## 🖼️ Demo
> Search *"RRR"* → Auto-fetches all film details → Save to Excel in one click

<p align="center">
  <img width="1280" height="610" alt="1782127951332" src="https://github.com/user-attachments/assets/7daccc21-3771-4e1c-acce-921354847a03" />
</p>

<p align="center">
  <img width="1280" height="605" alt="1782127950955" src="https://github.com/user-attachments/assets/666e7cb2-22c2-4795-901a-afce0ca8a022" />
</p>

<p align="center">
  <img width="861" height="207" alt="1782127961654" src="https://github.com/user-attachments/assets/83d3a8e7-e972-49a3-b29e-d431f3fb9cd5" />
</p>

---
## ✨ Features
- 🔍 Search any film → auto-fetch poster, rating, genre, cast, plot, language
- 💾 Save film data directly to a formatted Excel sheet
- 📋 View all tracked films in a clean table
- ✏️ Update Rights Status, Agreement Expiry, Follow-up Status
- ⬇️ Download Excel report anytime
- 🎯 Built for real content acquisition workflows
---
## 🛠️ Tech Stack
| Layer | Technology |
|---|---|
| Backend | Python, Flask, Flask-CORS |
| API | OMDB API (Free) |
| Excel | openpyxl |
| Frontend | HTML, CSS, JavaScript |
---
## 🚀 How to Run
**1. Clone the repository**
```bash
git clone https://github.com/yourusername/filmvault-tracker.git
cd filmvault-tracker
```
**2. Install dependencies**
```bash
pip install -r requirements.txt
```
**3. Run the app**
```bash
python app.py
```
**4. Open in browser**
```
http://localhost:5000
```
---
## 📁 Project Structure
```
filmvault-tracker/
│
├── app.py            # Flask backend + OMDB API + Excel operations
├── index.html        # Frontend UI
├── requirements.txt  # Python dependencies
└── README.md
```
---
## 💡 How It Works
1. User searches a film name in the browser
2. Flask backend calls OMDB API and fetches film metadata
3. Film details displayed as a card with poster
4. User sets Rights Status, Expiry Date, Follow-up Status
5. Click Save → data written to `films.xlsx` with formatted columns
6. All saved films visible in table with edit option
7. Download full Excel report anytime
---
## 📊 Excel Output Columns
| Column | Description |
|---|---|
| Film Name | Title of the film |
| Year | Release year |
| Language | Film language |
| Genre | Genre categories |
| Director | Director name |
| Cast | Main cast |
| IMDB Rating | Rating from OMDB |
| Plot | Film plot summary |
| Rights Status | Available / Acquired / Expired |
| Agreement Expiry | Contract expiry date |
| Follow-up Status | Pending / In Progress / Completed |
| Added On | Date record was created |
---
## 🔑 API Used
**OMDB API** — Free movie database API
- 1000 free requests/day
- No credit card required
- Data sourced from IMDB
---
## 🎯 Real World Use Case
This tool mirrors actual content acquisition workflows:
| App Feature | Real Acquisition Task |
|---|---|
| Search + fetch film details | Review new film submissions |
| Save to Excel | Maintain content database |
| Rights Status tracking | Monitor acquisition status |
| Expiry Date column | Track agreement renewals |
| Follow-up Status | Coordinate with producers |
---
## 🎓 What I Learned
- REST API integration and JSON parsing
- Excel automation with openpyxl
- Flask backend with multiple routes
- Full-stack web development
- Real-world content acquisition workflows
- Media and OTT industry processes
---
## 👨‍💻 Author
Built by Mohit Tambe
- 📧 mohitmac171@email.com
---
*Built to understand and automate content acquisition workflows in the OTT/media industry.*
