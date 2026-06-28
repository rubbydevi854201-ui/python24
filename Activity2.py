class Employee:

    def __init__(self):
        print('Employee created')

    def __def__(self):
        print("Destructor called")

def Creat_obj():
    print('Making Object...')
    obj = Employee()
    print('function end...')
    return obj

print('calling Creat_obj() function...')
obj = Creat_obj()
print('Program End...')