def not_string(str):
    if "not" in str:
        print(str)
    else:
        print("not"+str)
    
not_string("cat")
not_string("not")
"""
Given a string, return a new string where "not" has been added to the front.
However, if the string already begins with "not", return the string unchanged.
not_string("cat") returns "notcat"
not_string("not") returns not
"""

def swap(lst):
    least=min(lst)
    for i in range(len(lst)):
        if lst[i]==least:
            lst[i]=lst[0]
    lst[0]=least
    print(lst)

swap([5,4,3,2,1])

"""
Given a list, find the minimum element in the list and swap it with the first
element in the list. Return the list.
swap([5,4,3,2,1]) returns [1, 4, 3, 2, 5]
"""

def count_spaces(string):
    ans=sum(1 for val in string if val==" ")
    print(ans)
count_spaces("the cow jumped over the moon")
"""
Use comprehension to count the number of spaces in a string.
*** Important: your code must use comprehensions and should not be more than
two lines of code including the return statement ***
count_spaces("the cow jumped over the moon") returns 5
"""

def sum67(nums):
    sum1=0
    index6=0
    index7=0
    if 6 not in nums:
        return sum(val for val in nums)
    for i in range(len(nums)):
        if nums[i]==6:
            index6=i
        elif nums[i]==7:
            index7=i
    for i in range(index6):
        sum1=sum1+nums[i]
    for i in range(index7+1,len(nums)):
        sum1=sum1+nums[i]
    return sum1
print(sum67([1,2,2]))
print(sum67([1,2,2,6,99,99,7]))
print(sum67([1,1,6,7,2]))
'''
Return the sum of the numbers in the array, except ignore sections
of numbers starting with a 6 and extending to the next 7
(every 6 will be followed by at least one 7).
Return 0 for no numbers.
sum67([1, 2, 2]) → 5
sum67([1, 2, 2, 6, 99, 99, 7]) → 5
sum67([1, 1, 6, 7, 2]) → 4
'''

def minmaxdiff(nums):
    if len(nums)==1:
        return nums[0]
    else:
        min1=min(nums)
        max1=max(nums)
        diff=max1-min1
        return diff
print(minmaxdiff([1,2,3,4,5]))
print(minmaxdiff([1]))
"""
Given an array length 1 or more of ints, return the difference between the largest
and smallest values in the array.
minmaxdiff([1,2,3,4,5]) returns 4
"""

