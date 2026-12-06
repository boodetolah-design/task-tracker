import json
import sys
if len(sys.argv) == 1:
    sys.exit("pls enter your command")
command = sys.argv[1]
if command == "add":
    if len(sys.argv) == 3:
        print("adding:", sys.argv[2])
        try:
            with open("tasks.json","r") as f:
                tasks=json.load(f)
        except FileNotFoundError:
            tasks=[]
            
        tasks.append({"title":sys.argv[2],"done":False })
        with open("tasks.json","w") as f:
            json.dump(tasks,f)

    else:
        sys.exit(" please enter your task")
elif command=="delete":
    
    try:
        with open("tasks.json","r") as f:
            tasks=json.load(f)
    except FileNotFoundError:
        sys.exit("there is no tasks in the list")
    try:
        if len(sys.argv) == 2:
            sys.exit("enter the number of the task you want to delete")
        position=int(sys.argv[2])-1
        if position < 0 or position >= len(tasks): 
            sys.exit(f"there is no task to delete {sys.argv[2]}")
        tasks.pop(position)
        
    except ValueError:
        sys.exit("ERROR : enter only the task number")
      
   

    with open("tasks.json","w") as f:
        json.dump(tasks,f)


    





elif command== "list":  
    #load the tasks from json
    #do a loop that reachs all of the tasks 
    #print them
 try:
    with open("tasks.json","r") as f:
        tasks=json.load(f)
  
        for i ,task in enumerate(tasks, start=1):
            mark=""
            if task["done"] :  #if tasks is done mark x beside it
                mark="x"
            print(i,task["title"], mark)
                
                
 except FileNotFoundError:
     tasks=[]

elif command == "mark-done":
        try:
          with open("tasks.json","r") as f: #load the tasks

            tasks=json.load(f)
            if len(sys.argv) == 2:
                sys.exit("enter the task number")#if the user only mark-done exit and display this message
            try:
            
             position=int(sys.argv[2]) - 1 #turn the user number into position
            except ValueError:
             sys.exit("only integer number")   

            if position < 0 or position >= len(tasks): #if the  position less then 0 or bigger or equal to tasks index exit the cdod
                 sys.exit(f"there is no task at {sys.argv[2]}")
          
            tasks[position]["done"]= True #change the task 
           
          with open("tasks.json","w") as f: #save the whole list
                    
            json.dump(tasks,f)
            
        except FileNotFoundError:#if there is no file show this message and exit
    
            sys.exit("there is no tasks in the list")


else:
     print("unknown command")

