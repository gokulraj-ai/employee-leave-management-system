from src.database import get_connection

def leave_history_report():
    
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT e.name, e.department, l.start_date, l.end_date, l.reason, l.status
        FROM leaves l
        JOIN employees e ON l.emp_id = e.emp_id
        ORDER BY e.name, l.start_date
    """
    cursor.execute(query)
    rows = cursor.fetchall()

    if not rows:
        print("\n⚠️  No leave records found.")
    else:
        print(f"\n{'Name':<20} {'Dept':<15} {'From':<12} {'To':<12} {'Reason':<20} {'Status':<12}")
        print("-" * 91)
        for row in rows:
            print(f"{row[0]:<20} {row[1]:<15} {str(row[2]):<12} {str(row[3]):<12} {row[4]:<20} {row[5]:<12}")

    cursor.close()
    conn.close()