"""Part 1: Problem statement: https://adventofcode.com/2024/day/1
Purpose of the code: Calculate the sum of all the differences between the smallest numbers of two list

Code steps:
- Separate the two lists
- Arrange the lists in ascending order ( list[i] < list[i+1])
- Make the difference for each numbers ( list1[i]-list2[i] -> list[i] )
- Sum all differences and return final result

Part 2 : Problem statement: https://adventofcode.com/2024/day/1#part2
Purpose of the code: Calculate a similarity score which is the sum of all the numbers in the left list after multiplying each number by the number of times it appears in the right list.

Code steps:
- Count the number of times a number from the left list appear on the right list
- Multiply the number by the precedent count
- Sum all of that

"""

import os

dir_path = os.path.dirname(__file__)

def separate_lists():
    """Separate the two lists of numbers in the text file to make it easier to manipulate, and arrange it in ascending order."""
    with open(os.path.join(dir_path, "numberList.txt"), "r") as locationID:
        content = locationID.read().split()
    
    list1, list2 = [], []

    for i in range(len(content)):
        if i %2 ==0:
            list1.append(int(content[i]))
        else:
            list2.append(int(content[i]))

    list1 = sorted(list1)
    list2 = sorted(list2)

    return list1, list2

def sum_of_differences(list1: list, list2: list) -> int:
    """Calculate the sum of all the differences between the two number of the same index in two lists."""
    differences = []
    for i in range(len(list1)):
        difference = abs(list1[i]-list2[i])
        differences.append(difference)
    return sum(differences)

def similarity_score(list1:list, list2:list) -> int:
    """Calculate the similarity score"""
    # Count the number of times a number from left apears on right
    similarity_list = []
    score = 0
    for number in list1:
        for number2 in list2:
            if number == number2:
                score +=1
        similarity_list.append(number*score)
        score =0
        
    return sum(similarity_list)

list1, list2 = separate_lists()
print(similarity_score(list1, list2))

