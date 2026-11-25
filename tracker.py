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
    print(sys.argv)
else:
     print("unknown command")

