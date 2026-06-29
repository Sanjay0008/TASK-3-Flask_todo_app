from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def home():

    return render_template(
        'index.html',
        tasks=tasks
    )


@app.route('/add', methods=['POST'])
def add_task():

    task = request.form['task']

    if task:

        tasks.append(task)

    return redirect('/')


@app.route('/delete/<int:id>')
def delete_task(id):

    if id < len(tasks):

        tasks.pop(id)

    return redirect('/')


@app.route('/edit/<int:id>')
def edit_task(id):

    return render_template(
        'edit.html',
        task=tasks[id],
        id=id
    )


@app.route('/update/<int:id>', methods=['POST'])
def update_task(id):

    new_task = request.form['task']

    tasks[id] = new_task

    return redirect('/')


if __name__ == "__main__":

    app.run(debug=True)