
Stack = []

Defined_words = {}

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
    del fields[0]
    name = ""
    definition = ""
    for field in fields.copy():
        del fields[0]
        if field == ';':
            break
        if len(name) == 0:
            name = field
        else:
            definition += (field + " ")
    else:
        print("Error: no ';' in word definition")
        return False, fields
    Defined_words[name] = definition
    return True, fields

def display_stack(fields):
    for x in Stack:
        print(f"{x} ", end="")
    del fields[0]
    return True, fields

def display_words(fields):
    for x in Native_words:
        print(f"{x} ", end="")
    for x in Defined_words:
        print(f"{x} ", end="")
    del fields[0]
    return True, fields

Native_words = {
          "."     : pop_and_display  \
        , "+"     : add              \
        , "-"     : subtract         \
        , "*"     : multiply         \
        , "/"     : divide           \
        , ":"     : define_word      \
        , ".s"    : display_stack    \
        , "WORDS" : display_words    \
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
    if (word := Native_words.get(fields[0])) != None:
        return word(fields)
    if (word := Defined_words.get(fields[0])) != None:
        word_fields = word.split(None)
        return process(word_fields)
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
                break   # something failed
        if ret == True:
            print(" ok")

if __name__ == "__main__":
    main()
