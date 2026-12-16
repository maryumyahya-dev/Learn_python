
# from pathlib import Path

# def readfileandfolder():
#     path = Path('.')
#     items = list(path.rglob('*'))

#     for i, item in enumerate(items):
#         print(f"{i+1} : {item}")


# def createfile():

#     try:
#         readfileandfolder()

#         name = input("Please tell your file name: ")
#         p = Path(name)

#         if not p.exists() and p.is_file():
#             with open(p, 'w') as fs:
#                 data = input("What you want to write in this file: ")
#                 fs.write(data)

#             print("File created successfully")

#         else:
#             print("This file already exists")

#     except Exception as err:
#         print(f"An error occurred: {err}")


# def readfile():

#     try:

#          readfileandfolder()
#          name = input("which file you want to read")
#          p = Path(name) 
#          if p.exists() and p.is_file():
#             with open(p,'r') as fs:
#                   data = fs.read()
#                   print(data)
#             print("read successfully")
#          else:
#             print("the file does not exist")
#     except Exception as err:
#         print(f"an erro occured as {err}")  


# def updatefile():

#  try:   
#     readfileandfolder()
#     name = input("tell which file you want to update:")
#     p = Path(name)
#     if p.exists() and p.is_file():
#           print("press 1 for changing the name:")
#           print("press 2 for overwriting the data:")
#           print("press 3 for append the data:")

#           res = int(input("tell your respose:"))  

#           if res == 1:
#               name2 = input ("tell your new file name:")
#               p2 = Path(name2)
#               p.rename(p2)    
#           if res == 2:
#                with open(p,'w') as fs:
#                    data = input("tell what you want to write this is overwrite the data:")
#                    fs.write(data)
    
#           if res == 3:
#                with open(p,'a') as fs:
#                     data = input("tell what you want to append this is overwrite the data:")
#                     fs.write(" "+data)
#  except Exception as err:
#      print(f"an error occured as {err}")
              

     
# print("Press 1 for creating a file")
# print("Press 2 for reading a file")
# print("Press 3 for updating a file")
# print("Press 4 for deleting a file")

# check = int(input("Tell your response: "))

# if check == 1:
#     createfile()

# if check == 2:
#     readfile()

# if check == 3:
#     updatefile()

# if check == 4:
#     deletefile()    


# from pathlib import Path

# def readfileandfolder():
#     path = Path('.')
#     items = list(path.rglob('*'))

#     for i, item in enumerate(items):
#         print(f"{i+1} : {item}")


# def createfile():

#     try:
#         readfileandfolder()

#         name = input("Please tell your file name: ")
#         p = Path(name)

#         if not p.exists():
#             with open(p, 'w') as fs:
#                 data = input("What you want to write in this file: ")
#                 fs.write(data)

#             print("File created successfully")

#         else:
#             print("This file already exists")

#     except Exception as err:
#         print(f"An error occurred: {err}")


# def readfile():

#     try:
#         readfileandfolder()

#         name = input("Which file you want to read: ")
#         p = Path(name)

#         if p.exists() and p.is_file():
#             with open(p, 'r') as fs:
#                 data = fs.read()
#                 print(data)

#             print("Read successfully")

#         else:
#             print("The file does not exist")

#     except Exception as err:
#         print(f"An error occurred: {err}")


# def updatefile():

#     try:
#         readfileandfolder()

#         name = input("Tell which file you want to update: ")
#         p = Path(name)

#         if p.exists() and p.is_file():

#             print("Press 1 for changing the name")
#             print("Press 2 for overwriting the data")
#             print("Press 3 for append the data")

#             res = int(input("Tell your response: "))

#             if res == 1:
#                 name2 = input("Tell your new file name: ")
#                 p2 = Path(name2)
#                 p.rename(p2)
#                 print("File renamed successfully")

#             elif res == 2:
#                 with open(p, 'w') as fs:
#                     data = input("Tell what you want to write: ")
#                     fs.write(data)

#                 print("Data overwritten successfully")

#             elif res == 3:
#                 with open(p, 'a') as fs:
#                     data = input("Tell what you want to append: ")
#                     fs.write(" " + data)

#                 print("Data appended successfully")

#             else:
#                 print("Invalid choice")

#     except Exception as err:
#         print(f"An error occurred: {err}")


# def deletefile():

#     try:
#         readfileandfolder()

#         name = input("Tell which file you want to delete: ")
#         p = Path(name)

#         if p.exists() and p.is_file():
#             p.unlink()
#             print("File deleted successfully")

#         else:
#             print("The file does not exist")

#     except Exception as err:
#         print(f"An error occurred: {err}")


# print("Press 1 for creating a file")
# print("Press 2 for reading a file")
# print("Press 3 for updating a file")
# print("Press 4 for deleting a file")

# check = int(input("Tell your response: "))

# if check == 1:
#     createfile()

# elif check == 2:
#     readfile()

# elif check == 3:
#     updatefile()

# elif check == 4:
#     deletefile()

# else:
#     print("Invalid choice")

from pathlib import Path


def readfileandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    files = [item for item in items if item.is_file()]

    if not files:
        print("No files found")
        return None

    for i, item in enumerate(files, start=1):
        print(f"{i} : {item}")

    try:
        check = int(input("Please select file number: "))

        if 1 <= check <= len(files):
            return files[check - 1]

        else:
            print("Invalid file number")
            return None

    except ValueError:
        print("Please enter a valid number")
        return None


def createfile():
    try:
        name = input("Please tell your file name: ")
        p = Path(name)

        if not p.exists():
            p.parent.mkdir(parents=True, exist_ok=True)

            with open(p, "w") as fs:
                data = input("What you want to write in this file: ")
                fs.write(data)

            print("FILE CREATED SUCCESSFULLY")

        else:
            print("This file already exists")

    except Exception as err:
        print(f"An error occurred: {err}")


def readfile():
    try:
        p = readfileandfolder()

        if p is not None:
            with open(p, "r") as fs:
                data = fs.read()
                print(data)

    except Exception as err:
        print(f"An error occurred: {err}")


def updatefile():
    try:
        p = readfileandfolder()

        if p is not None:
            with open(p, "a") as fs:
                data = input("What you want to add in this file: ")
                fs.write("\n" + data)

            print("FILE UPDATED SUCCESSFULLY")

    except Exception as err:
        print(f"An error occurred: {err}")


def deletefile():
    try:
        p = readfileandfolder()

        if p is not None:
            p.unlink()
            print("FILE DELETED SUCCESSFULLY")

    except Exception as err:
        print(f"An error occurred: {err}")


while True:

    print("\nPress 1 for creating a file")
    print("Press 2 for reading a file")
    print("Press 3 for updating a file")
    print("Press 4 for deleting a file")
    print("Press 0 for exit")

    try:
        check = int(input("Please tell your response: "))

        if check == 1:
            createfile()

        elif check == 2:
            readfile()

        elif check == 3:
            updatefile()

        elif check == 4:
            deletefile()

        elif check == 0:
            print("Program exited")
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Please enter a valid number")