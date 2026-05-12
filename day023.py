import pandas as pd

my_data = [5, 10, 15, 20] # one-dimensional array 

# students_marks = [[100, 90, 80],[98, 100, 0],[88, 77, 66]] # two-dimensional array

#     [0] [1] [2]
# [0]: 100 90 80 
# [1]: 98 100 0
# [2]: 88 77 66

# print(students_marks[0][0])
# print(students_marks[2][1])

series = pd.Series(data = my_data, index=['A', 'B', 'C', 'D'])

# print(series.iloc[0]) # direct access via position 
# print(series['A']) # direct access via index

# id -> 2011, 2012, ... 

id_sc = [2045 ,3719 ,2804 ,9071, 8721,2342,2134,2345,2234, 1234, 2352]
emails = []

# numOfStudents = len(students)

for x in id_sc:
    emails.append(f"{x}@gmail.com")

# for el in emails:
#     print(el)

# emails.append(2)
# print(len(emails) == len(id_sc))

s_series = pd.Series(data = emails  , index = id_sc)

for idd in id_sc:
    print(f"{idd}:  {s_series[idd]}")
# print(s_series)


print("Hello to my github")