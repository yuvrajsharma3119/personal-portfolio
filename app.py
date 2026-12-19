from flask import Flask, render_template_string
from data import PROFILE, PROJECTS

app = Flask(__name__)

TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{{ profile.name }} | Portfolio</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 720px; margin: 40px auto; padding: 0 20px; line-height: 1.6; }
    .card { border: 1px solid #ddd; border-radius: 8px; padding: 16px; margin-top: 12px; }
  </style>
</head>
<body>
  <header>
    <h1>{{ profile.name }}</h1>
    <p><strong>{{ profile.role }}</strong></p>
    <p>{{ profile.bio }}</p>
  </header>

  <main>
    <h2>Projects</h2>
    {% for project in projects %}
      <div class="card">
        <h3>{{ project.title }}</h3>
        <p>{{ project.description }}</p>
        <a href="{{ project.url }}" target="_blank">View on GitHub</a>
      </div>
    {% endfor %}
  </main>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(TEMPLATE, profile=PROFILE, projects=PROJECTS)

if __name__ == "__main__":
    app.run(debug=True)
