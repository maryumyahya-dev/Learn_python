"""File Handling is a Python concept that allows us to create, read, write, update
   , and manage files using Python programs"""


p = open("Loops/for_loop.py")
print(p.read())

r = open("practice.txt",'w')
r.write("hello this is Ali and i m writing inside this file")
r.close()


r = open("practice.txt",'a')
r.write("hello this is Ali and i m writing inside this file. you want to read this.")
r.close()