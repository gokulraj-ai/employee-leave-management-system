from src.database import get_connection

def apply_leave(emp_id: int, start_date: str, end_date: str, reason: str):
    
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO leaves (emp_id, start_date, end_date, reason)
        VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (emp_id, start_date, end_date, reason))
    conn.commit()

    print(f"\n✅ Leave applied! Request ID: {cursor.lastrowid} (Status: Pending)")
    cursor.close()
    conn.close()


def view_pending_leaves():
    
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT l.leave_id, e.name, l.start_date, l.end_date, l.reason
        FROM leaves l
        JOIN employees e ON l.emp_id = e.emp_id
        WHERE l.status = 'Pending'
    """
    cursor.execute(query)
    rows = cursor.fetchall()

    if not rows:
        print("\n✅ No pending leave requests.")
    else:
        print(f"\n{'ID':<6} {'Name':<20} {'From':<12} {'To':<12} {'Reason':<25}")
        print("-" * 75)
        for row in rows:
            print(f"{row[0]:<6} {row[1]:<20} {str(row[2]):<12} {str(row[3]):<12} {row[4]:<25}")

    cursor.close()
    conn.close()


def update_leave_status(leave_id: int, status: str):
    
    conn = get_connection()
    cursor = conn.cursor()

    query = "UPDATE leaves SET status = %s WHERE leave_id = %s"
    cursor.execute(query, (status, leave_id))
    conn.commit()

    if cursor.rowcount == 0:
        print(f"\n⚠️  Leave ID {leave_id} not found.")
    else:
        print(f"\n✅ Leave ID {leave_id} has been {status}.")

    cursor.close()
    conn.close()