list = [
    [1, 2, 3, 4, 5],  #safe     #safe
    [5, 4, 3, 2, 1],  #safe     #safe
    [1, 3, 2, 4, 5],  #unsafe   #safe
    [1, 5, 6, 9, 10], #unsafe   #unsafe
    [11, 7, 5, 3, 1], #unsafe   #unsafe
    [10, 7, 4, 1, 0], #safe     #safe
    [1, 1, 3, 4, 6]   #unsafe   #safe
]

safe_counter = 0

for report in list:
    safe = False
    if report[0] < report[1]:

        for i in range(len(report)-1):
            if report[i] < report[i+1]:
                if abs(report[i] - report[i+1]) >= 1 and abs(report[i] - report[i+1]) <= 3:
                    if i == len(report)-2:
                        safe_counter += 1
                        safe = True
                else:
                    break
            else:
                break
    if report[0] > report[1]:
        for i in range(len(report)-1):
            if report[i] > report[i+1]:
                if abs(report[i] - report[i+1]) >= 1 and abs(report[i] - report[i+1]) <= 3:
                    if i == len(report)-2:
                        safe_counter += 1
                        safe = True
                else:
                    break
            else:
                break
    
    if safe == False:
        pseudo_report = report.copy()


            
tete = [2, 5, 78, 456, 1234]

tete.reverse()
# print(tete.pop(2))
print(tete)