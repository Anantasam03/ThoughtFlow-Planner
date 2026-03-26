# 💡 ThoughtFlow: Smart Idea Planner

ThoughtFlow is an interactive, Python-based web application built with Streamlit. It acts as a smart idea planner that takes a simple thought (like a travel destination or a tech project) and automatically enriches it with descriptions, visual inspiration, and helpful third-party resources. Users can save their ideas to a MySQL database, filter them by category, and export them to a CSV file.

## ✨ Features

- **🧠 Smart Auto-Summaries:** Automatically fetches a brief context/description using the Wikipedia API.
- **📸 Dynamic Visuals:** Pulls contextual placeholder images using LoremFlickr.
- **🔗 Intelligent Resource Links:** Generates custom third-party links based on the category:
  - _Travel:_ TripAdvisor, Google Maps, Airbnb.
  - _Tech:_ GitHub, Stack Overflow.
  - _General:_ Google Search.
- **💾 Persistent Storage:** Integrates fully with a MySQL database to Create, Read, and Delete saved ideas.
- **📂 Organization & Filtering:** Instantly filter your saved database by category.
- **📥 CSV Export:** Download your planned ideas (or filtered subsets) directly to an Excel-ready CSV file.

---

## 🛠️ Technologies Used

- **Frontend & Framework:** [Streamlit](https://streamlit.io/)
- **Language:** Python
- **Database:** MySQL
- **APIs & Libraries:** \* `wikipedia` (Data fetching)
  - `urllib.parse` (URL formatting)
  - `pandas` (Data manipulation & CSV export)
  - `mysql-connector-python` (Database connection)

---

## 💻 Local Setup & Installation

Follow these steps to run the app on your local machine.

### 1. Prerequisites

- Python 3.8 or higher installed.
- A local MySQL server running (e.g., XAMPP, WAMP, or standalone MySQL).

### 2. Database Setup

Open your MySQL command line or a GUI tool like MySQL Workbench and run the following SQL script to create the database and table:

```sql
CREATE DATABASE thoughtflow_db;
USE thoughtflow_db;

CREATE TABLE saved_ideas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(100),
    idea_name VARCHAR(255),
    description TEXT,
    saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

```

# Install Dependencies

pip install streamlit wikipedia mysql-connector-python pandas

# Configuration

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "your_password_here" # Leave empty if no password is set
DB_NAME = "thoughtflow_db"

---

# Run the Application

streamlit run app.py

https://gemini.google.com/app/45657706ff8a5cc2
