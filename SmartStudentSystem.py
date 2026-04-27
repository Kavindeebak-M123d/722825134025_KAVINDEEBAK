import hashlib
import datetime

# ---------- Models ----------

class User:
    """Represents a user with authentication and role."""
    def __init__(self, username, email, password, role="student"):
        self.username = username
        self.email = email
        self.password_hash = hashlib.sha256(password.encode()).hexdigest()
        self.role = role
        self.join_date = datetime.datetime.now().strftime("%Y-%m-%d")

    def check_password(self, password):
        """Verify user password."""
        return self.password_hash == hashlib.sha256(password.encode()).hexdigest()


class Resource:
    """Represents a study resource uploaded by users."""
    def __init__(self, title, subject, semester, content, user_id):
        self.id = len(all_resources) + 1
        self.title = title
        self.subject = subject
        self.semester = semester
        self.content = content
        self.user_id = user_id
        self.status = "pending"


# ---------- Storage ----------

all_users = {}
all_resources = []
current_user = None


# ---------- Core Functions ----------

def create_admin():
    """Create default admin account."""
    if "admin" not in all_users:
        all_users["admin"] = User("admin", "admin@mail.com", "admin123", "admin")


def register():
    """Register a new user."""
    username = input("User ID: ")
    if username in all_users:
        print("User already exists")
        return

    email = input("Email: ")
    password = input("Password: ")

    all_users[username] = User(username, email, password)
    print("Registration successful")


def login():
    """Authenticate user login."""
    global current_user

    username = input("User ID: ")
    password = input("Password: ")

    user = all_users.get(username)
    if user and user.check_password(password):
        current_user = user
        print("Login successful")
    else:
        print("Invalid credentials")


def upload_resource():
    """Upload a new resource (student only)."""
    if not current_user or current_user.role != "student":
        print("Login as student required")
        return

    title = input("Title: ")
    subject = input("Subject: ")
    semester = input("Semester: ")
    content = input("Link: ")

    res = Resource(title, subject, semester, content, current_user.username)
    all_resources.append(res)

    print("Resource submitted for review")


def browse_resources():
    """Display approved resources."""
    approved = [r for r in all_resources if r.status == "approved"]

    if not approved:
        print("No resources available")
        return

    for i, r in enumerate(approved, 1):
        print(f"{i}. {r.title} ({r.subject}, {r.semester})")

    choice = int(input("Select: ")) - 1
    if 0 <= choice < len(approved):
        print("Link:", approved[choice].content)


def my_resources():
    """Show resources uploaded by current user."""
    if not current_user:
        return

    user_res = [r for r in all_resources if r.user_id == current_user.username]

    for r in user_res:
        print(f"{r.title} - {r.status}")


# ---------- Admin Functions ----------

def review_resources():
    """Admin reviews pending resources."""
    for r in all_resources:
        if r.status == "pending":
            print(f"{r.title} by {r.user_id}")
            choice = input("Approve (a) / Reject (r): ")

            if choice == "a":
                r.status = "approved"
            elif choice == "r":
                r.status = "rejected"


def admin_panel():
    """Admin dashboard for managing system."""
    if current_user.role != "admin":
        print("Access denied")
        return

    while True:
        print("\n1. Review Resources\n2. View Users\n3. Back")
        choice = input("Choice: ")

        if choice == "1":
            review_resources()
        elif choice == "2":
            for u in all_users.values():
                print(u.username, "-", u.role)
        elif choice == "3":
            break


def logout():
    """Logout current user."""
    global current_user
    current_user = None
    print("Logged out")


# ---------- Main Menu ----------

def main():
    """Main program loop."""
    create_admin()

    while True:
        if current_user:
            print("\n1. Browse\n2. Upload\n3. My Resources\n4. Admin\n5. Logout\n6. Exit")
            choice = input("Choice: ")

            if choice == "1":
                browse_resources()
            elif choice == "2":
                upload_resource()
            elif choice == "3":
                my_resources()
            elif choice == "4" and current_user.role == "admin":
                admin_panel()
            elif choice == "5":
                logout()
            elif choice == "6":
                break

        else:
            print("\n1. Login\n2. Register\n3. Browse\n4. Exit")
            choice = input("Choice: ")

            if choice == "1":
                login()
            elif choice == "2":
                register()
            elif choice == "3":
                browse_resources()
            elif choice == "4":
                break


if __name__ == "__main__":
    main()
