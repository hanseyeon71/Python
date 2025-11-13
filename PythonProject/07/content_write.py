import os

open('t.txt', 'w').close()
with open('t.txt', 'r') as f:
    print(f.read())

    if os.path.exists(file):
         input('Really')