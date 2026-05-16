class Task:
    def __init__(self, title, due_date, priority, category, status): #stores task
        self.title = title
        self.due_date = due_date
        self.priority = priority
        self.category = category
        self.status = status

    def __str__(self):
        return f'[{self.status}] {self.title} | Due: {self.due_date} | Priority: {self.priority} | Category: {self.category}'
    

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self):
        title = input('Enter task title: ')
        due_date = input('Enter due date: ')
        priority = input('Choose priority(High, Medium, Low): ') 
        category = input('Enter category: ')
        status = 'Not started'
        task = Task(title, due_date, priority, category, status)
        self.tasks.append(task)
        print('Task added!')

    def view_tasks(self): #View all added tasks
        if len(self.tasks) == 0:
            print('No tasks yet!')
        else:
            print("=== ALL TASKS ===")
            print(" ")
            for i, task in enumerate(self.tasks, 1):
                print(f'{i}. {task}')

    def delete_task(self):
        self.view_tasks()
       # for i, task in enumerate(self.tasks, 1):
            #    print(f'{i}. {task}')
        try:
            which_del = int(input('Choose task to delete: '))
            task = self.tasks[which_del - 1]
            self.tasks.pop(which_del - 1)
            print(f"{task.title} removed!")
        except ValueError:
            print("Please enter a valid number!")
        except IndexError:
            print("Task does not exist!")

    def update_status(self):
        self.view_tasks()
        try:
            which_update = int(input('Choose task to update status: '))
            task = self.tasks[which_update - 1]
            print("Status options: \n -> Not started \n -> In progress \n -> Done ")
            new_status = input('Choose status: ')
            if new_status.lower() == 'not started':
                task.status = 'Not started'
            elif new_status.lower() == 'in progress':
                task.status = 'In progress'
            elif new_status.lower() == 'done':
                task.status = 'Done'
            else:
                print("Invalid status!")  
            print(f"{task.title} updated!")
        except ValueError:
            print("Please enter a valid number!")
        except IndexError:
            print("Task does not exist!")
    
    def filter_by_status(self):
        print("1. Not started \n2. In progress \n3. Done")
        which_filter_status = input('Which status to filter by? ')
        found = False
        for i, task in enumerate(self.tasks, 1):
                if which_filter_status.lower() == task.status.lower():
                    print(f'{i} {task}')
                    found = True
        if not found: 
            print('No tasks found!')

    def filter_by_priority(self):
        print("1. High \n2. Medium \n3. Low")
        which_filter_priority = input('Which priority to filter by? ')
        found = False
        for i, task in enumerate(self.tasks, 1):
                if which_filter_priority.lower() == task.priority.lower():
                    print(f'{i} {task}')
                    found = True
        if not found: 
            print('No tasks found!')

    def filter_by_category(self):
        which_filter_category = input('Which category to filter by? ')
        found = False
        for i, task in enumerate(self.tasks, 1):
                if which_filter_category.lower() == task.category.lower():
                    print(f'{i} {task}')
                    found = True
        if not found: 
            print('No tasks found!')

    def run(self):
        while True:
            print("╔═════════════════════╗")
            print("║   MY TASK MANAGER   ║")
            print("╚═════════════════════╝")
            print("1. Add task")
            print("2. View all tasks")
            print("3. Update status")
            print("4. Delete task")
            print("5. Filter by status")
            print("6. Filter by priority")
            print("7. Filter by category")
            print("8. Save & Quit")

            tell_me = (input("Choose option: "))
            print(" ")
            print(" ")

            if tell_me == '1':
                self.add_task()
            elif tell_me == '2':
                self.view_tasks()
            elif tell_me == '3':   
                self.update_status()
            elif tell_me == '4':
                self.delete_task()
            elif tell_me == '5':
                self.filter_by_status()
            elif tell_me == '6':
                self.filter_by_priority()
            elif tell_me == '7':
                self.filter_by_category()
            elif tell_me == '8':
                self.save_tasks()
                break
            else:
                print("Invalid choice! Please choose 1-8")

    def save_tasks(self):
        with open("MyTaskManager.txt", "w") as f:
            #f.write("╔═════════════════════╗\n")
            #f.write("║   MY TASK MANAGER   ║\n")
            #f.write("╚═════════════════════╝\n")
            #f.write({self.view_tasks()})
            for task in self.tasks:
                f.write(f"{task.title},{task.due_date},{task.priority},{task.category},{task.status}\n")
            print("Results saved to MyTaskManager.txt!")

    def load_tasks(self):
        try:
            with open("MyTaskManager.txt", "r") as f:
                lines = f.readlines()
                for line in lines:
                    parts = line.strip().split(",")
                    if len(parts) == 5:  # only process valid task lines!
                        task = Task(parts[0], parts[1], parts[2], parts[3], parts[4])
                        self.tasks.append(task)
            print("Tasks loaded! ✅")
        except FileNotFoundError:
            print("No saved tasks found!")


manager = TaskManager()
manager.load_tasks()  # load saved tasks first!
manager.run()

    

    




