from flask import Flask, request, jsonify, render_template, redirect, url_for

app = Flask(__name__)

# In-memory storage
workouts = []
next_id = 1

# FUNCTIONALITY 2 — View All Workouts
@app.route('/')
def index():
    return render_template('index.html', workouts=workouts)

# FUNCTIONALITY 1 — Log a Workout (HTML form)
@app.route('/add', methods=['GET', 'POST'])
def add_workout():
    global next_id
    if request.method == 'POST':
        workout = {
            'id': next_id,
            'exercise': request.form['exercise'],
            'sets': request.form['sets'],
            'reps': request.form['reps'],
            'weight_kg': request.form['weight_kg'],
            'date': request.form['date']
        }
        workouts.append(workout)
        next_id += 1
        return redirect(url_for('index'))
    return render_template('add.html')

# FUNCTIONALITY 3 — View One Workout
@app.route('/workout/<int:workout_id>')
def view_workout(workout_id):
    workout = next((w for w in workouts if w['id'] == workout_id), None)
    return render_template('view.html', workout=workout)

# FUNCTIONALITY 4 — Edit Workout
@app.route('/edit/<int:workout_id>', methods=['GET', 'POST'])
def edit_workout(workout_id):
    workout = next((w for w in workouts if w['id'] == workout_id), None)
    if request.method == 'POST':
        workout['exercise'] = request.form['exercise']
        workout['sets'] = request.form['sets']
        workout['reps'] = request.form['reps']
        workout['weight_kg'] = request.form['weight_kg']
        workout['date'] = request.form['date']
        return redirect(url_for('index'))
    return render_template('edit.html', workout=workout)

# FUNCTIONALITY 5 — Delete Workout
@app.route('/delete/<int:workout_id>')
def delete_workout(workout_id):
    global workouts
    workouts = [w for w in workouts if w['id'] != workout_id]
    return redirect(url_for('index'))

# REST API 1 — GET all workouts (JSON)
@app.route('/api/workouts', methods=['GET'])
def api_get_workouts():
    return jsonify(workouts)

# REST API 2 — POST log a workout (JSON)
@app.route('/api/workouts', methods=['POST'])
def api_add_workout():
    global next_id
    data = request.get_json()
    workout = {
        'id': next_id,
        'exercise': data['exercise'],
        'sets': data['sets'],
        'reps': data['reps'],
        'weight_kg': data['weight_kg'],
        'date': data['date']
    }
    workouts.append(workout)
    next_id += 1
    return jsonify(workout), 201

if __name__ == '__main__':
    app.run(debug=True)
