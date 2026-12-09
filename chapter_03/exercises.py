"""
3.1 -   Greet function was called with name = maggie, after that greet2 is called with with name = maggie. 
        The greet function is in a half complete state and the current call is greet2.
3.2 -   The function will keep calling indefinitely until memory of the program runs out causing a stack overflow error.
"""


def main():
    countdown(10)


def countdown(i):
    print(i)

    if i > 0:
        countdown(i - 1)
    else:
        return 

if __name__ == "__main__":
    main()
