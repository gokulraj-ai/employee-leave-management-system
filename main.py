from src.employee import add_employee, view_employees
from src.leave import apply_leave, view_pending_leaves, update_leave_status
from src.report import leave_history_report


def employee_menu():
    view_employees()
    name = input("\nEnter employee name: ").strip()
    dept = input("Enter department: ").strip()
    add_employee(name, dept)


def apply_leave_menu():
    view_employees()
    emp_id = int(input("\nEnter Employee ID: "))
    start = input("Start date (YYYY-MM-DD): ").strip()
    end = input("End date (YYYY-MM-DD): ").strip()
    reason = input("Reason: ").strip()
    apply_leave(emp_id, start, end, reason)


def manager_menu():
    view_pending_leaves()
    leave_id = int(input("\nEnter Leave ID to update: "))
    choice = input("Approve or Reject? (A/R): ").strip().upper()
    status = "Approved" if choice == "A" else "Rejected"
    update_leave_status(leave_id, status)


def main():
    while True:
        print("\n" + "=" * 40)
        print("   EMPLOYEE LEAVE MANAGEMENT SYSTEM")
        print("=" * 40)
        print("  1. Add Employee")
        print("  2. View All Employees")
        print("  3. Apply for Leave")
        print("  4. Manager: Approve/Reject Leave")
        print("  5. Leave History Report")
        print("  0. Exit")
        print("=" * 40)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            employee_menu()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            apply_leave_menu()
        elif choice == "4":
            manager_menu()
        elif choice == "5":
            leave_history_report()
        elif choice == "0":
            print("\n👋 Exiting... Bye!")
            break
        else:
            print("\n⚠️  Invalid choice. Try again.")


if __name__ == "__main__":
    main()