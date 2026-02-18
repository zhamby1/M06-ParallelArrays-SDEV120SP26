#this example will uses students at a college
#we will associate names with grades and ages

#parallel lists work the same way as normal lists, they are just associated using the same index
student_names = ["Zach", "Aly", "Tim", "Bob"]
student_ages = [18,19,20,21]
student_grades = ["A","B","C","D"]

#if you are displaying data with parallel lists we can call them individually

# print(student_names[0],student_ages[0],student_grades[0])

#or we can use the for loop with a range to make it easy to loop through all our data
for index in range(len(student_names)):
     print(student_names[index],student_ages[index],student_grades[index])