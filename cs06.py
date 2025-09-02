

import cowsay
import sys

#cowsay is a fun module that generates ASCII art of a cow saying something

if len(sys.argv) < 2:
    print("Usage: python cs06.py <message>")
    sys.exit(1)
else:
    message = " ".join(sys.argv[1:])
    cowsay.cow(message)
    



#APis in python

import json
import requests

if len(sys.argv) != 2:
    print("exiting not enough arguments")
    sys.exit(1)


response = requests.get("https://itunes.apple.com/search?entity=song&limit=50&term=" + sys.argv[1])


#json.dumps() takes a Python object and converts it to a JSON string.

# print(json.dumps(response.json(), indent=2))



#better way to do it

o = response.json()

for result in o['results']:
    print(f"{result['trackName']} by {result['artistName']}")