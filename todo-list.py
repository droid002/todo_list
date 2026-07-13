import time as t
#this is my python project
class todo:
    def __init__(self,l):
       self.l = l

    #append a task in the list
    def append_task(self,task):
        task = str(len(self.l)+1)+". "+task
        self.l.append(task)
        with open("task.txt","w") as f:
            f.write('\n'.join(self.l))

    #add a task on a specific index
    def add_task(self,task,index):
        self.l.insert(index,task)
        with open("task.txt","w") as f:
            f.write('\n'.join(self.l))   
    
    #remove the completed task
    def completed_task(self,index):
        self.l.pop(index)
        with open("task.txt","w") as f:
            f.write('\n'.join(self.l))
    
    #remove the task
    def remove_task(self,index):
        self.l.pop(index)
        with open("task.txt","w") as f:
            f.write('\n'.join(self.l))
    
    #show list
    def show_task(self):
        with open("task.txt","r") as f:
            print(f.read())


if __name__ == "__main__":
     with open("task.txt","r") as f:
       l = f.read().split("\n")

     obj = todo(l)
     
     while True:
        Time = t.localtime()
        print("Welcome to the terminal to do list.                       ",t.strftime("%a, %d %b %Y %H:%M:%S", t.localtime())
,"\nPlease choose one of the options:\n1.Append a task\n2.Add task\n3.Remove task\n4.Completed a task\n5.Show the list\n6.Close\n7.Reset the list")
        n = int(input())
        try:
            match(n):
                case 1:
                    print("Input the task.")
                    task = input()
                    obj.append_task(task.capitalize())
                    obj.show_task()
                case 2:
                    print("Input the task and its priority respectively")
                    task = input()
                    index =int(input())
                    task = str(index)+". "+task
                    obj.add_task(task.capitalize(),index)
                    obj.show_task()
                case 3:
                    index = int(input("Input the task priority:\n"))
                    obj.remove_task(index)
                    obj.show_task()
                case 4:
                    index = int(input("Input the task priority:\n"))
                    obj.completed_task(index)
                    obj.show_task()
                case 5:
                    obj.show_task()
                case 6:
                    print("Closing....")
                    break
                case 7:
                    print("Reseting the list.......")
                    obj.l = []
                    with open("task.txt","w") as f:
                        f.write('')
                case _:
                    print("Please select a valid option")
        except ValueError:
            print("Enter a valid value")

    
