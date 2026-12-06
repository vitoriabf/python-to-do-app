"""
todo.py - Vitoria Fontoura

This is a simple To-Do list application in Python.
"""

def readFile(fileName):
    try:
        with open(fileName) as f:
            return f.read()
    except:
        print("File does not exist")


def writeFile(fileName):
    with open("demofile.txt", "w") as f:
        f.write(input("Enter a task description: "))


writeFile("demofile.txt")
print(readFile("demofile.txt"))

