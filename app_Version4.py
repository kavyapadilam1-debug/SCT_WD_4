from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)
tasks = []

@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    title = request.form['title']
    list_name = request.form['list_name']
    due = request.form['due']
    due_dt = datetime.strptime(due, "%Y-%m-%dT%H:%M") if due else None
    task = {
        "id": len(tasks)+1,
        "title": title,
        "list_name": list_name,
        "due": due_dt,
        "completed": False
    }
    tasks.append(task)
    return redirect(url_for('index'))

@app.route("/complete/<int:task_id>")
def complete(task_id):
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = True
    return redirect(url_for('index'))

@app.route("/edit/<int:task_id>", methods=['POST'])
def edit(task_id):
    for task in tasks:
        if task['id'] == task_id:
            task['title'] = request.form['title']
            task['list_name'] = request.form['list_name']
            due = request.form['due']
            task['due'] = datetime.strptime(due, "%Y-%m-%dT%H:%M") if due else None
    return redirect(url_for('index'))

@app.route("/delete/<int:task_id>")
def delete(task_id):
    global tasks
    tasks = [task for task in tasks if task['id'] != task_id]
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)