import sqlite3

connection = sqlite3.connect("todos.db")

columns = [
    row[1]
    for row in connection.execute("PRAGMA table_info(todos)")
]

if "due_date" not in columns:

    connection.execute("""
        ALTER TABLE todos
        ADD COLUMN due_date DATE DEFAULT NULL
    """)

    connection.commit()

    print("Due date column added successfully!")

else:

    print("Due date column already exists.")

connection.close()