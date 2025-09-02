# unit test in python

def main():
    if (test_square()):
      print("All tests passed!")


def square(x):
    return x * x  # Multiplicación para calcular el cuadrado


def test_square():
    # we use assert to check if the function works as expected
    # if assert fails it raises an error


    try:
      print(f"Testing square(2) == 4...")
      assert square(2) == 4

    except AssertionError:
      print("Test failed: square(2) did not return 4")
      return
    
    try:
      print(f"Testing square(3) == 9...")
      assert square(3) == 9
    
    except AssertionError:
      print("Test failed: square(3) did not return 9")
      return

    try:
      print(f"Testing square(-3) == 9...")
      assert square(-3) == 9
    
    except AssertionError:
      print("Test failed: square(3) did not return 9")
      return
    
    try:
      print(f"Testing square(-3) == -9...")
      assert square(-3) == -9
    
    except AssertionError:
      print("Test failed: square(-3) did not return -9")
      return




#we test strings


def strings(name = "world"):
   return f"hello, {name}"


def test_strings():
   try:
      for name in ["Luis,Alex,Eric"]:
          print(strings(name))
          assert strings(name) == f"hello, {name}"
   except AssertionError:
      print(f"Test failed: strings({name}) did not return 'hello, {name}'")
      return


if __name__ == "__main__":
    main()