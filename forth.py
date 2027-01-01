FORTH_TRUE = -1   # Actually, Forth considers any non-zero value to be TRUE
FORTH_FALSE = 0

Stack = []

User_defined_words = {}

def check_stack(n):
    if (ret := len(Stack) < n):
        print("Error: Stack underflow")
    return not ret

def pop_and_display(fields):
    if check_stack(1) != True:
        return False,fields
    print(f"{Stack.pop()} ", end="")
    del fields[0]
    return True,fields

def add(fields):
    if check_stack(2) != True:
        return False,fields
    Stack.append(Stack.pop() + Stack.pop())
    del fields[0]
    return True,fields

def subtract(fields):
    if check_stack(2) != True:
        return False,fields
    Stack.append(-(Stack.pop() - Stack.pop()))
    del fields[0]
    return True,fields

def multiply(fields):
    if check_stack(2) != True:
        return False,fields
    Stack.append(Stack.pop() * Stack.pop())
    del fields[0]
    return True,fields

def divide(fields):
    if check_stack(2) != True:
        return False,fields
    divisor = Stack.pop()
    dividend = Stack.pop()
    Stack.append(dividend // divisor)
    del fields[0]
    return True,fields

def modulus(fields):
    if check_stack(2) != True:
        return False,fields
    divisor = Stack.pop()
    dividend = Stack.pop()
    Stack.append(dividend % divisor)
    del fields[0]
    return True,fields

def divide_w_rem(fields):
    if check_stack(2) != True:
        return False,fields
    divisor = Stack.pop()
    dividend = Stack.pop()
    Stack.append(dividend % divisor)
    Stack.append(dividend // divisor)
    del fields[0]
    return True,fields

def absolute(fields):
    if check_stack(1) != True:
        return False,fields
    del fields[0]
    n = Stack.pop()
    Stack.append(n if n >= 0 else -n)
    return True,fields

def negate(fields):
    if check_stack(1) != True:
        return False,fields
    del fields[0]
    Stack.append(-(Stack.pop()))
    return True,fields

def minimum(fields):
    if check_stack(2) != True:
        return False,fields
    del fields[0]
    if Stack[-1] < Stack[-2]:
        del Stack[-2]
    else:
        del Stack[-1]
    return True,fields

def maximum(fields):
    if check_stack(2) != True:
        return False,fields
    del fields[0]
    if Stack[-1] > Stack[-2]:
        del Stack[-2]
    else:
        del Stack[-1]
    return True,fields

def equal(fields):
    if check_stack(2) != True:
        return False,fields
    del fields[0]
    if Stack[-2] == Stack[-1]:
        Stack.append(FORTH_TRUE)
    else:
        Stack.append(FORTH_FALSE)
    del Stack[-3:-1]
    return True,fields

def not_equal(fields):
    if check_stack(2) != True:
        return False,fields
    del fields[0]
    if Stack[-2] != Stack[-1]:
        Stack.append(FORTH_TRUE)
    else:
        Stack.append(FORTH_FALSE)
    del Stack[-3:-1]
    return True,fields

def less_than(fields):
    if check_stack(2) != True:
        return False,fields
    del fields[0]
    if Stack[-2] < Stack[-1]:
        Stack.append(FORTH_TRUE)
    else:
        Stack.append(FORTH_FALSE)
    del Stack[-3:-1]
    return True,fields

def greater_than(fields):
    if check_stack(2) != True:
        return False,fields
    del fields[0]
    if Stack[-2] > Stack[-1]:
        Stack.append(FORTH_TRUE)
    else:
        Stack.append(FORTH_FALSE)
    del Stack[-3:-1]
    return True,fields

def logic_true(fields):
    del fields[0]
    Stack.append(FORTH_TRUE)
    return True,fields

def logic_false(fields):
    del fields[0]
    Stack.append(FORTH_FALSE)
    return True,fields

# In logic operations, always test for FORTH_FALSE (0), because Forth considers all non-zero values to be TRUE
def logic_and(fields):
    if check_stack(2) != True:
        return False,fields
    del fields[0]
    if (Stack[-2] != FORTH_FALSE) and (Stack[-1] != FORTH_FALSE):
        Stack.append(FORTH_TRUE)
    else:
        Stack.append(FORTH_FALSE)
    del Stack[-3:-1]
    return True,fields

def logic_or(fields):
    if check_stack(2) != True:
        return False,fields
    del fields[0]
    if (Stack[-2] != FORTH_FALSE) or (Stack[-1] != FORTH_FALSE):
        Stack.append(FORTH_TRUE)
    else:
        Stack.append(FORTH_FALSE)
    del Stack[-3:-1]
    return True,fields

def logic_invert(fields):
    if check_stack(1) != True:
        return False,fields
    del fields[0]
    Stack.append(FORTH_FALSE if Stack.pop() != FORTH_FALSE else FORTH_TRUE)
    return True,fields

def if_cond(fields):
    if check_stack(1) != True:
        return False,fields
    del fields[0]
    true_action = []
    false_action = []
    action = true_action
    if_count = 1    # keep track of nested IFs
    for field in fields.copy():
        del fields[0]
        if field == 'IF':
            if_count += 1
        elif field == 'ELSE':
            # does this ELSE match the current IF?
            if if_count == 1:
                # yes
                action = false_action
                continue
        elif field == 'THEN':
            if_count -= 1
            # does this THEN match the current IF?
            if if_count == 0:
                # yes
                break
        action.append(field)
    else:
        print("Error: no 'THEN' in IF")
        return False,fields
    print(f"if_cond(): {true_action=}, {false_action=}, remaining {fields=}")
    ret = parse_line(true_action if Stack.pop() != FORTH_FALSE else false_action)
    return ret,fields

def abort_cond(fields):
    if check_stack(1) != True:
        return False,fields
    del fields[0]
    message = ""
    for field in fields.copy():
        del fields[0]
        if field == '"':
            break
        message += (field + " ")
    else:
        print("Error: no trailing '\"' in ABORT\"")
        return False,fields
    if Stack.pop() != FORTH_FALSE:
        Stack.clear()
        print(message)
    return True,fields

def do_loop(fields):
    if check_stack(2) != True:
        return False,fields
    del fields[0]
    start_ix = Stack.pop()
    end_ix = Stack.pop()
    body = []
    do_count = 1    # keep track of nested DOs
    for field in fields.copy():
        del fields[0]
        if field == 'DO':
            do_count += 1
        elif field == 'LOOP':
            # does this LOOP go with the current DO?
            if (do_count := do_count - 1) == 0:
                # yes
                break
        body.append(field)
    else:
        print("No matching 'LOOP' found in DO")
        return False,fields
    for i in range(start_ix, end_ix):
        ret = parse_line(body.copy())
    return ret,fields

def swap(fields):
    if check_stack(2) != True:
        return False,fields
    del fields[0]
    Stack.append(Stack[-2])
    del Stack[-3]
    return True,fields

def duplicate(fields):
    if check_stack(1) != True:
        return False,fields
    del fields[0]
    Stack.append(Stack[-1])
    return True,fields

def over(fields):
    if check_stack(2) != True:
        return False,fields
    del fields[0]
    Stack.append(Stack[-2])
    return True,fields

def rotate(fields):
    if check_stack(3) != True:
        return False,fields
    del fields[0]
    Stack.append(Stack[-3])
    del Stack[-4]
    return True,fields

def drop(fields):
    if check_stack(1) != True:
        return False,fields
    del fields[0]
    Stack.pop()
    return True,fields

def display_string(fields):
    del fields[0]
    output = ""
    for s in fields.copy():
        del fields[0]
        if s == '"':
            break;
        output += (s + " ")
    else:
        print("Error: no closing '\"' in string")
        return False, fields
    print(output, end="")
    return True,fields

def see(fields):
    del fields[0]
    if len(fields) == 0:
        print("No word name specified")
        return False,fields
    if (word := User_defined_words.get(fields[0])) == None:
        print(f"Word '{fields[0]}' not defined")
        return False,fields
    print(f": {fields[0]}")
    print(f"  {word} ;")
    del fields[0]
    return True,fields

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
        return False,fields
    User_defined_words[name] = definition
    return True,fields

def forget(fields):
    del fields[0]
    try:
        del User_defined_words[fields[0]]
    except KeyError:
        print(f"Error: user-defined word '{fields[0]}' not found")
    del fields[0]
    return True,fields

def marker(fields):
    del fields[0]
    print("Word 'MARKER' not supported")
    return False,fields

def include(fields):
    del fields[0]
    if len(fields) == 0:
        print(f"No file name specified")
        return False,fields
    try:
        with open(fields[0], 'r') as file:
            for line in file:
                parse_line(line.split(None))
    except FileNotFoundError:
        print(f"File '{fields[0]}' not found")
        return False,fields
    del fields[0]
    return True,fields

def display_stack(fields):
    del fields[0]
    for x in Stack:
        print(f"{x} ", end="")
    return True,fields

def display_words(fields):
    del fields[0]
    for x in Native_words:
        print(f"{x} ", end="")
    for x in User_defined_words:
        print(f"{x} ", end="")
    return True,fields

Native_words = {
        # Integer arithmetic
          '+'        : add              \
        , '-'        : subtract         \
        , '*'        : multiply         \
        , '/'        : divide           \
        , 'MOD'      : modulus          \
        , '/MOD'     : divide_w_rem     \
        , 'ABS'      : absolute         \
        , 'NEGATE'   : negate           \
        , 'MIN'      : minimum          \
        , 'MAX'      : maximum          \
        # Comparison
        , '='        : equal            \
        , '<>'       : not_equal        \
        , '<'        : less_than        \
        , '>'        : greater_than     \
        # Logic
        , 'TRUE'     : logic_true       \
        , 'FALSE'    : logic_false      \
        , 'AND'      : logic_and        \
        , 'OR'       : logic_or         \
        , 'INVERT'   : logic_invert     \
        # Conditional
        , 'IF'       : if_cond          \
        , 'ABORT"'   : abort_cond       \
        # Flow control
        , 'DO'       : do_loop          \
        # Stack manipulation
        , 'SWAP'     : swap             \
        , 'DUP'      : duplicate        \
        , 'OVER'     : over             \
        , 'ROT'      : rotate           \
        , 'DROP'     : drop             \
        # Displaying
        , '.'        : pop_and_display  \
        , '."'       : display_string   \
        , 'SEE'      : see              \
        # Word definition
        , ':'        : define_word      \
        , 'FORGET'   : forget           \
        , 'MARKER'   : marker           \
        # File I/O
        , 'INCLUDE'  : include          \
        # Debugging
        , '.s'       : display_stack    \
        , 'WORDS'    : display_words    \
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
    # print(f"process(): {fields=}")
    if (word := Native_words.get(fields[0])) != None:
        return word(fields)
    if (word := User_defined_words.get(fields[0])) != None:
        return process(word.split(None))
    # no word matching fields[0] is defined; is fields[0] a number?
    ret,fields = number(fields)
    if ret != True:
        print(f"Error: '{fields[0]}' is neither an integer nor a defined word")
        del fields[0]
    return ret,fields

def parse_line(fields):
    ret = True
    while len(fields) > 0:
       ret,fields = process(fields)
       if ret != True:
            break   # something failed
    return ret

def main():
    while True:  
        if parse_line(input().split(None)) == True:
            print(" ok")

if __name__ == "__main__":
    main()
