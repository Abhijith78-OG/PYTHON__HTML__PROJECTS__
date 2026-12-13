# Boolean constants
print(True, False, None)

# Control flow
if True and not False:
    print("if/and/not works!")

for i in range(3):
    if i in [0, 1, 2]:
        print("for/in:", i)
    elif i == 2:
        print("elif/==:", i)
    else:
        pass  # do nothing

while True:
    break  # exit loop immediately

# Functions and definitions
def outer():
    x = 10
    def inner():
        nonlocal x   # modify outer scope variable
        x += 5
        return x
    return inner()

print("nonlocal demo:", outer())

# Classes
class Demo:
    def __init__(self, val):
        self.val = val
    def show(self):
        return self.val

obj = Demo("class works!")
print(obj.show())

# Exception handling
try:
    raise ValueError("oops!")  # raise keyword
except ValueError as e:        # except/as keywords
    print("Caught:", e)
finally:
    print("finally always runs")

# Async / Await
import asyncio

async def greet():
    await asyncio.sleep(1)
    print("async/await works!")

asyncio.run(greet())

# Other keywords in action
global_var = "I am global"

def use_global():
    global global_var
    global_var = "changed by global keyword"

use_global()
print(global_var)

# Lambda
square = lambda n: n * n
print("lambda:", square(5))

# With (context manager)
with open("temp.txt", "w") as f:
    f.write("with keyword demo")

# Assert
assert 2 + 2 == 4

# Del
temp = [1, 2, 3]
del temp[0]
print("del:", temp)

# Yield (generator)
def gen():
    yield "first"
    yield "second"

for item in gen():
    print("yield:", item)
try:
    # --- your demo code here ---
    print("async/await works!")
finally:
    input("Press Enter to exit...")

