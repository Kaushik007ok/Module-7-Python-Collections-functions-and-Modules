import datetime   # Module for working with date and time


users = []   # List to store registered usernames
posts = []   # List to store posts (each post is a dictionary)


# Function: User Login
def login():
    """Handle user login or registration."""
    print("------ LOGIN ------")
    username = input("Enter your username: ").strip()

    # Validate username not empty
    if username == "":
        print("Username cannot be blank!\n")
        return None

    # If new user, add to users list
    if username not in users:
        users.append(username)
        print(f"New user '{username}' registered successfully!\n")
    else:
        print(f"Welcome back, {username}!\n")

    return username


# Function: Create a Post
def create_post(username):
    """Create a new post linked to the logged-in user."""
    print("------ CREATE POST ------")

    title = input("Enter post title: ").strip()
    description = input("Enter post description: ").strip()

    # Validate input fields
    if title == "" or description == "":
        print("Title and Description cannot be blank!\n")
        return

    # Ask if user wants to enter date manually or auto
    choice = input("Enter date manually? (y/n): ").lower()
    if choice == "y":
        date = input("Enter date (YYYY-MM-DD): ")
    else:
        date = datetime.date.today()  # auto-generate today's date

    # Create a post dictionary
    post = {
        "author": username,
        "title": title,
        "description": description,
        "date": date
    }

    # Add post to list
    posts.append(post)
    print("\nPost created successfully!\n")


# Function: View All Posts
def view_all_posts():
    """Display all posts neatly."""
    print("------ ALL POSTS ------")

    if not posts:
        print("No posts available yet.\n")
        return

    for post in posts:
        print(f"Author     : {post['author']}")
        print(f"Title      : {post['title']}")
        print(f"Date       : {post['date']}")
        print(f"Description: {post['description']}")
        print("-" * 30)
    print()


# Function: Search Posts by Username
def search_posts_by_user():
    """Search and show posts made by a specific user."""
    print("------ SEARCH POSTS ------")
    search_name = input("Enter username to search: ").strip()

    if search_name == "":
        print("Username cannot be blank!\n")
        return

    # Filter posts by matching author name
    user_posts = [p for p in posts if p["author"].lower() == search_name.lower()]

    if not user_posts:
        print(f"No posts found for user '{search_name}'.\n")
    else:
        print(f"Posts by {search_name}:")
        for post in user_posts:
            print(f"Title      : {post['title']}")
            print(f"Date       : {post['date']}")
            print(f"Description: {post['description']}")
            print("-" * 30)
    print()


# Main Function
def main():
    """Main menu loop for PostBoard."""
    print("===== Welcome to PostBoard =====\n")

    username = login()
    if not username:
        return  # stop program if no username entered

    while True:
        print("------ MENU ------")
        print("1. Create a Post")
        print("2. View All Posts")
        print("3. Search Posts by Username")
        print("4. Logout / Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_post(username)
        elif choice == "2":
            view_all_posts()
        elif choice == "3":
            search_posts_by_user()
        elif choice == "4":
            print(f"Goodbye, {username}!")
            break
        else:
            print("Invalid choice! Please try again.\n")


# Program Execution 
if __name__ == "__main__":
    main()
