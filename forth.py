import sys

Stack = []

def check_stack(n):
    if (ret := len(Stack) < n):
        print("Error: Stack underflow")
    return not ret

def pop_and_display(fields):
    if check_stack(1) != True:
        return False,fields
    print(f"{Stack.pop()}", end="")
    del fields[0]
    return True, fields

def add(fields):
    if check_stack(2) != True:
        return False,fields
    Stack.append(Stack.pop() + Stack.pop())
    del fields[0]
    return True, fields

def subtract(fields):
    if check_stack(2) != True:
        return False,fields
    Stack.append(-(Stack.pop() - Stack.pop()))
    del fields[0]
    return True, fields

def multiply(fields):
    if check_stack(2) != True:
        return False,fields
    Stack.append(Stack.pop() * Stack.pop())
    del fields[0]
    return True, fields

def divide(fields):
    if check_stack(2) != True:
        return False,fields
    divisor = Stack.pop()
    dividend = Stack.pop()
    Stack.append(dividend // divisor)
    del fields[0]
    return True, fields

def define_word(fields):
    # FIXME
    del fields[0]
    return True, fields

def display_stack(fields):
    for x in Stack:
        print(f"{x} ", end="")
    del fields[0]
    return True, fields

Words = {
          "."  : pop_and_display  \
        , "+"  : add              \
        , "-"  : subtract         \
        , "*"  : multiply         \
        , "/"  : divide           \
        , ":"  : define_word      \
        , ".s" : display_stack    \
        }

def number(fields):
    try:
        n = int(fields[0])
    except ValueError:
        return False,fields    # fields[0] is not an integer
    Stack.append(n)
    del fields[0]
    return True,fields

def process(fields):
    if (word := Words.get(fields[0])) != None:
        return word(fields)
    # no word matching fields[0] is defined; is fields[0] a number?
    ret,fields = number(fields)
    if ret != True:
        print(f"Error: '{fields[0]}' is neither a number nor a defined word")
        del fields[0]
    return ret,fields

def main():
    while True:  
        fields = input().split(None)
        ret = True
        while len(fields) > 0:
           ret,fields = process(fields)
           if ret != True:
                break
        if ret == True:
            print(" ok")

if __name__ == "__main__":
    main()
