# app/main.py
from app.todo import add_todo, view_todos, update_todo, mark_complete, delete_todo

def menu():
    print("\n📝 Todo CLI App")
    print("1. Add Todo")
    print("2. View Todos")
    print("3. Update Todo")
    print("4. Mark Complete")
    print("5. Delete Todo")
    print("6. Exit")

while True:
    menu()
    choice = input("Choose option: ")

    if choice == "1":
        title = input("Enter todo title: ")
        add_todo(title)

    elif choice == "2":
        todos = view_todos()
        if not todos:
            print("📭 No todos found")
        for t in todos:
            status = "✓" if t["completed"] else " "
            print(f"{t['id']}. [{status}] {t['title']}")

    elif choice == "3":
        todo_id = int(input("Enter todo ID: "))
        new_title = input("Enter new title: ")
        update_todo(todo_id, new_title)

    elif choice == "4":
        todo_id = int(input("Enter todo ID: "))
        mark_complete(todo_id)

    elif choice == "5":
        todo_id = int(input("Enter todo ID: "))
        delete_todo(todo_id)

    elif choice == "6":
        print("👋 Exiting App...")
        break

    else:
        print("❌ Invalid option")
