from flask import Flask, jsonify, request, render_template
# import requests

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello World"

@app.route('/about')
def about():
    return "About page"

@app.route('/user/<name>')
def user(name):
    return render_template('index.html', name=name)

@app.route('/api')
def api():
    data = {
        "name": "Shankar",
        "role": "Student"
    }

    return jsonify(data)

todo = []

@app.route('/add_task', methods=['POST'])
def addTask():
    data = request.get_json()
    todo.append(data)
    return jsonify({
        "message": "Added Task",
        "ToDo": todo
    })

li = []
@app.route('/user', methods=['POST'])
def getuser():
    data = request.get_json()
    if not data or 'name' not in data:
        return jsonify({
            "message": "All fields are needed!!"
        }), 401
    name = data['name']
    li.append(name)
    return jsonify({
        "message": name,
        "Users": li
    }), 201

# data  = {}

if __name__ == "__main__":
    app.run(debug=True)