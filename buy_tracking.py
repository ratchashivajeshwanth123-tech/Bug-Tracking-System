
bugs = []

def add_bug():
    print("\n--- Add New Bug ---")
    bug_id = len(bugs) + 1

    title = input("Enter bug title: ")
    description = input("Enter bug description: ")
    priority = input("Enter priority (High/Medium/Low): ")
    assigned_to = input("Enter team member name: ")

    bug = {
        "id": bug_id,
        "title": title,
        "description": description,
        "priority": priority,
        "assigned_to": assigned_to,
        "status": "Open"
    }

    bugs.append(bug)
    print("Bug added successfully!")


def view_bugs():
    print("\n--- All Bugs ---")

    if not bugs:
        print("No bugs found!")
        return

    for bug in bugs:
        print("\nBug ID:", bug["id"])
        print("Title:", bug["title"])
        print("Description:", bug["description"])
        print("Priority:", bug["priority"])
        print("Assigned To:", bug["assigned_to"])
        print("Status:", bug["status"])


def search_bug():
    bug_id = int(input("Enter Bug ID to search: "))

    for bug in bugs:
        if bug["id"] == bug_id:
            print("\nBug Found!")
            print("Title:", bug["title"])
            print("Description:", bug["description"])
            print("Priority:", bug["priority"])
            print("Assigned To:", bug["assigned_to"])
            print("Status:", bug["status"])
            return

    print("Bug not found!")


def update_bug():
    bug_id = int(input("Enter Bug ID to update: "))

    for bug in bugs:
        if bug["id"] == bug_id:
            print("1. Open")
            print("2. In Progress")
            print("3. Fixed")

            choice = input("Enter new status: ")

            if choice == "1":
                bug["status"] = "Open"
            elif choice == "2":
                bug["status"] = "In Progress"
            elif choice == "3":
                bug["status"] = "Fixed"
            else:
                print("Invalid choice!")
                return

            print("Bug status updated successfully!")
            return

    print("Bug not found!")


def main():
    while True:
        print("\n===== BUG TRACKING SYSTEM =====")
        print("1. Add Bug")
        print("2. View All Bugs")
        print("3. Search Bug")
        print("4. Update Bug Status")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_bug()
        elif choice == "2":
            view_bugs()
        elif choice == "3":
            search_bug()
        elif choice == "4":
            update_bug()
        elif choice == "5":
            print("Thank you for using Bug Tracking System!")
            break
        else:
            print("Invalid choice! Try again.")


main()
