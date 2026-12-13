def outer():
    x = 10
    print("Outer start:", x)

    def inner():
        nonlocal x
        x += 5
        print("Inner after nonlocal:", x)

    inner()
    print("Outer after inner:", x)

outer()

input("\nPress Enter to exit...")
