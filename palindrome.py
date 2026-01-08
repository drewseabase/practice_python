def is_palindrome(str):
    lowered_str = str.lower()
    left = 0
    right = len(lowered_str) - 1
  
    while left < right:

        if lowered_str[left] != lowered_str[right]:
            return False 
        
        left += 1
        right -= 1
    return True
        
str = input("Enter a string: ")

result = is_palindrome(str)
if result:
    print("Palindrome")
else:
    print("Not a Palindrome!")
