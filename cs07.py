#libraries
#we will create a few examples of using libraries in python




def main(name):
    hello(name)
    goodbye(name)


def hello(name):
    print("Hello, " + name + "!")


def goodbye(name):
    print("Goodbye, " + name + "!")


if __name__ == "__main__":
    main("World")  # default value when running directly