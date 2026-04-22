from flask import Flask, request, jsonify, render_template
import json
from logic import update_progress, generate_plan

app = Flask(__name__)

# --------------------------
# Load / Save Data
# --------------------------
def load_data():
    with open("data.json", "r") as f:
        return json.load(f)

def save_data(data):
    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)

# --------------------------
# Routes
# --------------------------
@app.route("/")
def home():
    return "UniFlow Backend Running"

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

# --------------------------
# Get Tasks
# --------------------------
@app.route("/tasks", methods=["GET"])
def get_tasks():
    data = load_data()
    return jsonify(data["tasks"])

# --------------------------
# Add Task
# --------------------------
@app.route("/add_task", methods=["POST"])
def add_task():
    data = load_data()
    new_task = request.json

    data["tasks"].append(new_task)
    save_data(data)

    return jsonify({"message": "Task added"})

# --------------------------
# Toggle Task Completion
# --------------------------
@app.route("/toggle_task", methods=["POST"])
def toggle_task():
    data = load_data()
    task_id = request.json["task_id"]

    for task in data["tasks"]:
        if task["task_id"] == task_id:
            task["completed"] = not task["completed"]

    updated = update_progress(data)
    save_data(updated)

    return jsonify(updated["stats"])

# --------------------------
# Generate Plan
# --------------------------
@app.route("/generate_plan", methods=["POST"])
def plan():
    data = load_data()
    return jsonify(generate_plan(data))

if __name__ == "__main__":
    app.run(debug=True)