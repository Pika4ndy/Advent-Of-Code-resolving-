"""Problem statement: https://adventofcode.com/2024/day/2
Count the number of same reports in the input file
    Safe report : a list of levels which is always increasing or decreasing by at least 1 and most 3
    Unsafe report : doesn't follow the safe report rule

Code steps :
- Separate each lines into list which will be separate a second time ( list[list[int]])
- Verify if the levels in report are increasing or decreasing
- iterate a counter for each safe report
"""

import os

def separate_reports():
    with open(os.path.join(os.path.dirname(__file__), 'Reports_list.txt')) as file:
        reports = file.read().splitlines()
    
    reports2 = []
    for report in reports:
        levels = report.split()
        reports2.append([int(level) for level in levels])
    return reports2


def is_safe(report):
    if report[0] < report[1]: #increasing
            for i in range(len(report)-1): # -1 to avoid index error (i+1 is defined only until len(report)-1)
                if report[i] < report[i+1]:
                    if abs(report[i] - report[i+1]) >= 1 and abs(report[i] - report[i+1]) <= 3:
                        if i == len(report)-2:
                            return True
                    else:
                        break
                else:
                    break
    if report[0] > report[1]: #decreasing
        for i in range(len(report)-1):
            if report[i] > report[i+1]:
                if abs(report[i] - report[i+1]) >= 1 and abs(report[i] - report[i+1]) <= 3:
                    if i == len(report)-2:
                        return True
                else:
                    break
            else:
                break
    
    return False


def number_of_safe_report(reports):
    safe_counter = 0
    for report in reports:
        if is_safe(report):
            safe_counter += 1

    return safe_counter
                
def number_of_safe_report_with_Problem_Dampener(reports):
    safe_counter = 0
    for report in reports:
        if is_safe(report):
            safe_counter += 1
        else:
            for i in range(len(report)):
                pseudo_report = report.copy()
                pseudo_report.pop(i)
                if is_safe(pseudo_report):
                    safe_counter += 1
                    break
    

    return safe_counter

reports = separate_reports()

print(number_of_safe_report_with_Problem_Dampener(reports))

# list = [7, 5, 6, 4, 1]
# for i in range(len(list)):
#     print(i)