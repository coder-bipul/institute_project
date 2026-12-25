#lists
#to reverse the list
list=[1,2,3,4,5,7,3,5,2,4,6,8,9]
list.reverse()
print(list)
#to sort the list
list.sort()
print(list)
#sorting in descending order
list.sort(reverse=True)
print(list)
list.sort(reverse=False)
print(list)

#nested list
employees=[["john",25,"male"],["jane",30,"female"],["bob",35,"male"]]
for employee in employees:
    print("Name:",employee[0])
    print("Age:",employee[1])
    print("Gender:",employee[2])
    print()
    print(employee[0][2])

students=[34,43,45,53,34,23,45,67,89,90]
print(f"the maximum number is: {max(students)}\n" f"the minimum number is: {min(students)}\n" f"the sum of the numbers is: {sum(students)}\n" f"the average of the numbers is: {sum(students)/len(students)}")