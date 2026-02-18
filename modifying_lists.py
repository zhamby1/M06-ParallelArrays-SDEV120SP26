#the downside of a for in loop is that becasue we do not use an index it is harder to change the contents inside of a list/array
#add five points to a list of test scores
test_scores = [70,80,90,55]

#to modify this we can do one of two things
#we can created a new list and add data to the new last that has been changed
new_scores = []

for score in test_scores:
    score = score + 5
    new_scores.append(score)


#shorthand debugging way to see what is inside a list
print("*******new scores**********")
print(new_scores)

print("*******old scores*********")
print(test_scores)

#you can actually work with python in the traditional since of looping through a list using a loop variable
#aka iterator or index variable
#this will allow you to modify the original list without making a new one
#we can use the len() function to determine the length of the list, and this will allow us to acccess the values directly using index
for i in range(len(test_scores)):
    test_scores[i] = test_scores[i] + 5

print("*****Test Score Modified********")
print(test_scores)