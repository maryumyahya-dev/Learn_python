"""A list is a collection of multiple items stored in a single variable. A list is ordered,
   changeable (mutable), and allows duplicate value"""


# indexing of list 

a = [12,13,14,15,16,True,34.5,print()]
print (a[6])

# slicing of list 

a = [12,13,14,15,16,True,34.5,print()]
print (a[0:5:1])

# for negative
a = [12,13,14,15,16,True,34.5,print()]
print (a[-2])

""" List traversing and methods .loop on list"""

# first way by using index print a list
a = [12,13,14,15,16]
for i in range(len(a)):
    print(a[i])

# print an index 
a = [12,13,14,15,16]
for i in range(len(a)):
    print(i) 

# second way directly on values
for i in a:
    print(i)       

    """List Methods"""
# 1. Append 
l = [1,2,3,4,5,6] 
l.append(7) 
l.append(8)
print(l)

# 2. Insert
l = [1,2,3,5,6] 
l.insert(3,4)

print(l)

# 3. Extend add multiple elemnts at the end 
l = [1,2,3,5,6]
p = [4,7,8]
l.extend(p)
print(l)

# 4. Remove 
l = [1,2,3,5,6]
l.remove(2)   # first occurence will be removed first 
print(l)



# list of positive and negative integers 

a = [45,78,12,-34,-12,16,-67] 
print("positive elements are")
for i in a:
   if i >= 0:
    print(i)  
print("negative elements are")
for i in a:
   if i <= 0:
      print(i)


# Mean of a List 
l = [45,12,6,16,22,44,32,67,48]
sum = 0 
for i in l:
   sum = sum+i
print(sum/len(l)) 

# Find largest number 
l = [345,17,88,94,786,356,764,928,75,33]
largest = l[0]
index = 0

for i in range(len(l)):
   if l[i] > largest :
      largest = l[i]
      index = i

print(f"your largest number is {largest} at index {index}")


# List is sorted or not

a = [12,13,14,15,16]
for i in range(len(a)-1):
   if a[i] < a[i+1]:
      continue
   else:
      print("your list is not sorted")
      break

else:
   print("your list is sorted")
   