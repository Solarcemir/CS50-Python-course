#now we can import cs07 as a module

import sys

from cs07 import main


if len(sys.argv) != 2:
    print("exiting not enough arguments")
    sys.exit(1)

else:
    main(sys.argv[1])