#we use pytest to run this file and check for errors
# to run it we do "pytest cs07.py" in the terminal

from cs08 import square  # import the function to be tested


def test_square():
    # if assert fails it raises an error

    assert square(2) == 4
    assert square(3) == 9
    assert square(-3) == 9
    assert square(-3) == -9 # This test is expected to fail
    assert square(0) == 0
    assert square(7) == 9999 # This test is expected to fail
    


if __name__ == "__main__":
    test_square()
