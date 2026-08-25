from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory store â€” keeps the demo simple and dependency-free
todos = [
    {"id": 1, "title": "Buy groceries", "done": False},
    {"id": 2, "title": "Read AI book", "done": False},
]
next_id = 3


@app.route("/todos", methods=["GET"])
def get_todos():
    """Return all todos."""
    return jsonify(todos), 200


@app.route("/todos", methods=["POST"])
def create_todo():
    """Create a new todo. Expects JSON body with title."""
    global next_id
    data = request.get_json()
    new_todo = {"id": next_id, "title": data["title"], "done": False}
    todos.append(new_todo)
    next_id += 1
    return jsonify(new_todo), 201


@app.route("/todos/<int:todo_id>", methods=["GET"])
def get_todo(todo_id):
    """Return a single todo by ID."""
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if todo is None:
        return jsonify({"error": "Todo not found"}), 404
    return jsonify(todo), 200


@app.route("/todos/search", methods=["GET"])
def search_todos():
    """Return todos whose title contains the given keyword (case-insensitive)."""
    query = request.args.get("q")
    if not query:
        return jsonify({"error": "q parameter is required"}), 400
    matches = [t for t in todos if query.lower() in t["title"].lower()]
    return jsonify(matches), 200


if __name__ == "__main__":
    app.run(debug=True)
