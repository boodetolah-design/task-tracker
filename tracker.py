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
    print("deleting...")
elif command== "list":  
    #load the tasks from json
    #do a loop that reachs all of the tasks 
    #print them
 try:
    with open("tasks.json","r") as f:
        tasks=json.load(f)
  
        for i in tasks:
         print(i["title"])
 except FileNotFoundError:
     tasks=[]
       
else:
     print("unknown command")

