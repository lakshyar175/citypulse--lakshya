# Arithmetic Operators
n1 = 10
n2 = 3
print(n1 + n2)   
print(n1 - n2)   
print(n1 * n2)   
print(n1 / n2)   
print(n1 // n2)  
print(n1 % n2)  
print(n1 ** n2)  

# Comparison Operators
print(5 == 5)   
print(5 != 3)   
print(7 > 4)    
print(3 < 1)    
print(5 >= 5)   
print(4 <= 3)   

# Logical Operators
is_admin = True
is_teacher = False
is_banned = False
print(is_admin and is_teacher)  
print(is_admin or is_teacher)   
print(not is_banned)            

# Assignment Operators
x = 5
x += 3
print(x)

x -= 2
print(x)

x *= 4
print(x)

# Putting It All Together
apples = 10
is_less = apples <= 5
is_more = apples >= 8
print(is_less)                
print(is_more)                
print(is_less or is_more)     
extra_apples = 3
apples += extra_apples
print(f"Total apples: {apples}")  