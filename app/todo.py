# app/todo.py
from app.storage import todos

def add_todo(title):
    """Add a new todo"""
    todo = {
        "id": len(todos) + 1,
        "title": title,
        "completed": False
    }
    todos.append(todo)
    print(f"✅ Added: {title}")

def view_todos():
    """Return all todos"""
    return todos

def update_todo(todo_id, new_title):
    """Update title of a todo"""
    for todo in todos:
        if todo["id"] == todo_id:
            todo["title"] = new_title
            print(f"✏️ Updated ID {todo_id} to '{new_title}'")
            return True
    print("❌ Todo not found")
    return False

def mark_complete(todo_id):
    """Mark a todo as completed"""
    for todo in todos:
        if todo["id"] == todo_id:
            todo["completed"] = True
            print(f"✔️ Todo ID {todo_id} marked complete")
            return True
    print("❌ Todo not found")
    return False

def delete_todo(todo_id):
    """Delete a todo"""
    global todos
    todos[:] = [t for t in todos if t["id"] != todo_id]
    print(f"🗑️ Todo ID {todo_id} deleted")
