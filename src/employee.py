from src.database import get_connection

def add_employee(name: str, department: str):

    conn = get_connection()
    cursor = conn.cursor()

    query = "INSERT INTO employees (name, department) VALUES (%s, %s)"
    cursor.execute(query, (name, department))
    conn.commit()

    print(f"\n✅ Employee '{name}' added successfully! ID: {cursor.lastrowid}")
    cursor.close()
    conn.close()


def view_employees():
    
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()

    if not rows:
        print("\n⚠️  No employees found.")
    else:
        print(f"\n{'ID':<6} {'Name':<20} {'Department':<20}")
        print("-" * 46)
        for row in rows:
            print(f"{row[0]:<6} {row[1]:<20} {row[2]:<20}")

    cursor.close()
    conn.close()