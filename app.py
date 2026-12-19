import json
import os
from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)
DATA_FILE = "projects.json"

def load_projects():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return [
        {
            "title": "Expense Tracker CLI",
            "description": "A command-line tool to track and manage expenses.",
            "link": "https://github.com/yuvrajsharma3119/expense-tracker-cli"
        }
    ]

def save_projects(projects):
    with open(DATA_FILE, "w") as f:
        json.dump(projects, f, indent=4)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Yuvraj Sharma | Portfolio</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 750px; margin: 40px auto; padding: 0 20px; color: #222; }
        .card { border: 1px solid #ddd; border-radius: 8px; padding: 16px; margin-bottom: 14px; }
        .delete-btn { color: #d93025; text-decoration: none; font-size: 14px; float: right; }
        form { background: #f8f9fa; padding: 16px; border-radius: 8px; margin-top: 24px; }
        input, textarea { width: 100%; padding: 8px; margin: 6px 0 12px; box-sizing: border-box; }
        button { background: #1a73e8; color: white; border: none; padding: 10px 16px; border-radius: 4px; cursor: pointer; }
    </style>
</head>
<body>
    <h1>Yuvraj Sharma</h1>
    <p><strong><i>B.Tech. Computer Science & Engineering Student</i></strong></p>
    <p>CS student building practical tools and web projects with Python.</p>

    <h2>Projects</h2>
    {% for p in projects %}
    <div class="card">
        <a class="delete-btn" href="/delete/{{ loop.index0 }}">Delete</a>
        <h3>{{ p.title }}</h3>
        <p>{{ p.description }}</p>
        <a href="{{ p.link }}" target="_blank">View on GitHub</a>
    </div>
    {% endfor %}

    <form action="/add" method="POST">
        <h3>+ Add New Project</h3>
        <input type="text" name="title" placeholder="Project Title" required>
        <textarea name="description" placeholder="Short description" required></textarea>
        <input type="url" name="link" placeholder="https://github.com/..." required>
        <button type="submit">Add Project</button>
    </form>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE, projects=load_projects())

@app.route("/add", methods=["POST"])
def add_project():
    projects = load_projects()
    projects.append({
        "title": request.form["title"],
        "description": request.form["description"],
        "link": request.form["link"]
    })
    save_projects(projects)
    return redirect("/")

@app.route("/delete/<int:index>")
def delete_project(index):
    projects = load_projects()
    if 0 <= index < len(projects):
        projects.pop(index)
        save_projects(projects)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
