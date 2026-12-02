def is_number_palindrome(num):
    if num < 0:
        return False
    original = num
    reversed_num = 0
    while num > 0:
        reversed_num = (reversed_num * 10) + (num % 10)
        num //= 10
    return original == reversed_num
print(is_number_palindrome(121))  
print(is_number_palindrome(-121))  
