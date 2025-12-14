#Function to reverse the string
def reverse(s):
    n = len(s)
    #Convert the string to list
    li = list(s)
    for i in range(n//2):
        #Swapping first and last, second and second last, and so on.
    
        li[i], li[n-i-1] = li[n-i-1], li[i]
    return "".join(li)

#Function to check the string is a palindrome
def checkPalindrome(s):
    #Ignoring case
    s = s.lower()
    rev_string = reverse(s)
    if s == rev_string:
        return True
    else:
        return False
    
inp = input("Enter string: ")
print(checkPalindrome(inp))
