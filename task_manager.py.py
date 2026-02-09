#=====importing libraries===========
'''This is the section where you will import libraries'''
from datetime import datetime

#====Login Section====
'''Here you will write code that will allow a user to login.
    - Your code must read usernames and password from the user.txt file
    - You can use a list or dictionary to store a list of usernames and passwords from the file
    - Use a while loop to validate your user name and password
'''
users = {}
try:
    with open('user.txt', 'r', encoding='utf-8-sig') as file:
        for line in file:
            if not line.strip():
                continue
            try:
                username, password = map(str.strip, line.strip().split(',', 1))
                users[username] = password
            except ValueError:
                print(f"Warning: skipping malformed line: {line.strip()}")
except FileNotFoundError:
    open('user.txt', 'a', encoding='utf-8-sig').close()
    print("Error: user.txt file not found. a new one has been created.")

formatted_output = ', '.join([f"{username} :{password}" for username, password in users.items()])
print(formatted_output)

# Login logic to define the username
username = input("Enter your username: ").strip()

# Check if username exists in users dictionary
if username not in users:
    print("Error: Username does not exist. Please register first.")
    exit()  

# check password 
password = input("Enter your password: ").strip()
if users[username] != password:
    print("Error: Incorrect password.")
    exit()  

while True:
    # Present the menu to the user and 
    # make sure that the user input is converted to lower case.
    if username == 'admin':
        menu_options = '''\nSelect one of the following options:
        r - register a user
        a - add task
        va - view all tasks
        vm - view my tasks
        ds - display statistics
        e - exit
        : '''
    else:
        menu_options = '''\nSelect one of the following options:
        a - add task
        va - view all tasks
        vm - view my tasks
        e - exit
        : '''
    
    menu = input(menu_options).lower()

    if menu == 'r':
        
        '''This code block will add a new user to the user.txt file
        - You can use the following steps:
            - Request input of a new username
            - Request input of a new password
            - Request input of password confirmation.
            - Check if the new password and confirmed password are the same
            - If they are the same, add them to the user.txt file,
              otherwise present a relevant message'''
        new_username = input("Enter the username for the new user: ").strip()

        if new_username in users:
            print(f"Error: The username '{new_username}' already exists.")
        else:
            new_password = input("Enter a password for the new user: ").strip()
            confirm_password = input("Confirm the password: ").strip()

            if new_password == confirm_password:
                # Add the new user to the users dictionary and save to user.txt
                users[new_username] = new_password
                try:
                    with open('user.txt', 'a', encoding='utf-8-sig') as f:
                        f.write(f"\n{new_username}, {new_password}") 
                    print(f"User '{new_username}' registered successfully.")
                except FileNotFoundError:
                    print("Error: user.txt file not found. Could not register the user.")
            else:
                print("Error: Passwords do not match. Please try again.")

    elif menu == 'a':
        
        '''This code block will allow a user to add a new task to task.txt file
        - You can use these steps:
            - Prompt a user for the following: 
                - the username of the person whom the task is assigned to,
                - the title of the task,
                - the description of the task, and 
                - the due date of the task.
            - Then, get the current date.
            - Add the data to the file task.txt
            - Remember to include 'No' to indicate that the task is not complete.'''
        person_responsible = input("Please enter the username of the person to whom the task is assigned: ").strip()

        if person_responsible not in users:
            print("Error: User does not exist.")
            continue

        task_title = input("Please enter the title of the task: ").strip()
        task_description = input("Please enter the description of the task: ").strip()

        
        task_title = task_title.replace(",", "|")
        task_description = task_description.replace(",", "|")

        while True:
            task_due_date = input("Please enter the due date (YYYY-MM-DD): ").strip()
            try:
                datetime.strptime(task_due_date, "%Y-%m-%d")  # Ensure the due date is valid
                break
            except ValueError:
                print("Error: Invalid date format. Please enter YYYY-MM-DD.")

        today = datetime.today().strftime("%Y-%m-%d")

        try:
            with open('tasks.txt', 'a', encoding='utf-8-sig') as f:
                f.write(f"\n{person_responsible.lower()}|{task_title}|{task_description}|{today}|{task_due_date}|No")
            print("Task added successfully.")
        except FileNotFoundError:
            print("Error: tasks.txt file not found. Could not add the task.")

    elif menu == 'va':
        
        '''This code block will read the task from task.txt file and
         print to the console in the format of Output 2 presented in the PDF
         You can do it in this way:
            - Read a line from the file.
            - Split that line where there is comma and space.
            - Then print the results in the format shown in the Output 2 in the PDF
            - It is much easier to read a file using a for loop.'''
        try:
            with open('tasks.txt', 'r', encoding='utf-8-sig') as file:
                tasks = file.readlines()

            if not tasks:
                print("No tasks available.")
            else:
                print("\n=== All tasks ===")
                for i, task in enumerate(tasks, 1):
                    data = [x.strip() for x in task.strip().split('|')]  # Split by pipe ('|')

                    if len(data) != 6:  # Ensure there are exactly 6 fields in each task
                        print(f"Warning: skipping malformed task entry -> {task.strip()}")
                        continue

                    task_owner, title, description, assigned_date, due_date, status = data
                    print(f"""
Task {i}:
    Title: {title}
    Description: {description}
    Assigned Date: {assigned_date}
    Due Date: {due_date}
    Status: {status}
                    """)
        except FileNotFoundError:
            print("Error: tasks.txt file not found. No tasks available.")

    elif menu == 'vm':
        
        '''This code block will read the task from task.txt file and
         print to the console in the format of Output 2 presented in the PDF
         You can do it in this way:
            - Read a line from the file
            - Split the line where there is comma and space.
            - Check if the username of the person logged in is the same as the 
              username you have read from the file.
            - If they are the same you print the task in the format of Output 2
              shown in the PDF '''
        try:
            with open('tasks.txt', 'r', encoding='utf-8-sig') as file:
                tasks = file.readlines()

            user_tasks = [task for task in tasks if task.strip().split('|')[0].strip().lower() == username.lower()]
        
            if not user_tasks:
                print("You have no assigned tasks.")
            else:
                print("\n=== Your Tasks ===")
                for i, task in enumerate(user_tasks, 1):
                    data = [x.strip() for x in task.strip().split('|')]  

                    if len(data) != 6:
                        print(f"Warning: skipping malformed task entry -> {task.strip()}")
                        continue

                    task_owner, title, description, assigned_date, due_date, status = data
                    print(f"""
Task {i}:
    Title: {title}
    Description: {description}
    Assigned Date: {assigned_date}
    Due Date: {due_date}
    Status: {status}
                    """)

                    print(f"Debugging:Extracted username = '{task_owner}', logged-in username = '{username}'")

        except FileNotFoundError:
            print("Error: tasks.txt file not found.")

    elif menu == 'ds':
        if username != 'admin':
            print("Error: only the admin user can access statistics.")
            continue

        with open('user.txt', 'r',encoding='utf-8-sig') as user_file:
            total_users = sum(1 for _ in user_file)

        with open('tasks.txt', 'r',encoding='utf-8-sig') as task_file:
            total_tasks = sum(1 for _ in task_file)

        print("\n===== statistics =====")
        print(f"Total number of users:{total_users}")
        print(f"Total number of tasks:{total_tasks}")

    elif menu == 'e':  
        print("Exiting the program...")
        break
    
    elif menu == 'e':
        print('Goodbye!!!')
        exit()

    else:
        print("You have entered an invalid input. Please try again")