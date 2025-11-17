leul =[]
def add():
    new = input("add a new leul item")
    leul.append(new)
def remov():
    remov = input("remove any item you whould like from leul")
    leul.remove(remov)
def body():
    print("hello")
    print("this is leul your todo list help")
    print(leul)
    print("if you wish to add an item press 1")
    print("if your wish is to remove an item pres 2")
    print("and if you wish to remove all the items in your list press 3")
    value = int(input())
    if value == 1:
        add()
    elif value == 2:
        remov()
    elif value == 3:
        leul.clear()
    else:
        print("this is an invalid variable please try again")
while True:
    body()