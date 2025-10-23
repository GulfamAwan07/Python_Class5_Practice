# OPERATORS !!!!!!!!!!!!

#  1. Arithematic operators
# => +,-,/,*,%,//,**

num1: int = 7
num2: int = 5
print(num1 + num2)
print(num1 - num2)
print(num1 / num2)  # output type always FLOAT
print(num1 * num2)
print(num1**num2)  # power
print(num1 // num2)  # floor devision: always move to down
print(num1 % num2)

a: int = float(
    input("Enter any Interger Number")
)  # Taking number as an input from User
c: int = float(
    input("Enter any Integer Number")
)  ## @ print treat as string thats why we use float, int => tell the datatype
print(a + c)

#---------------------------------------------------------------------------

# # #  """"""   Operations as STRING """"""""
a: str = "2"
print(a)
a += "3"  # write next to previos value like concatination
print(a)


#-------------------------------------------------------------------------


# #      # **** Assignment operator **** #
# #   #   => =, +=, -=, *=, /=
n1: int = 7  # equal is an assignment oper
n1 += 9  # add 9 in above n1
print(n1)  # print final n1 value

n1 -= 3
print(n1)

n1 *= 2
print(n1)

n1 /= 2
print(n1)

n1 **= 3
print(n1)

n1 //= 3
print(n1)

#------------------------------------------------------------------------------------------

# # ****   Walrus Operator     ***#

print(n2 := 65)  # :=    =>to directly print and assign a value at a Time
#    in walrus operator can't define data type.

#-----------------------------------------------------------------------------------------

# ****   COMPARISON OPERATOR    ****#

print(n1 := 7)  # assign and Print at a time    n1=7
print(n2 := 10)  # assign and Print at a time    n2=10

print(n1 == n2)  # false      comparison
print(n1 > n2)  # false      greater than
print(n1 < n2)  # true       less than
print(n1 >= n2)  # false      greater or equal
print(n1 <= n2)  # True       less or equal
print(n1 != n2)  # True     not equal to

#-----------------------------------------------------------------------------------------------

#   ****Logical Operator    ********#

# """
#           three Logical operators :
#           1: and
#           2: or
#           3: not
# """


# and
check: bool = True and True and True  # All true then should True
print(check)

check1: bool = True and False and True and True  # if have one False then should False
# interpreter stops, when first False arrived, not move further
# Python interpreter: interpretes from left to right of screen
print(check1)


check2: bool = False and False and False  # all False then  should False
print(check2)


# # or
try1: bool = True or False  # if one true then should true
print(try1)

try2 : bool = False or False
print(try2)

try3 : bool = True or True
print(try3)


# # not

print( prac := True)  # True
print(prac1 := not True)  # not will inverse and output will False

name1 : str = "Gulfam"
print(not name1 == "Gulfam")   # will do Fasle

#----------------------------------------------------------------------------------

#   *******   Identity Operator    *****#
#  1. is
#  2. is not
# These is and is not operators Comapres at Object Level, and till id level.
num1: int = 1000
num2: int = 1000
print(
    id(num1)
)  # num1 and num2, both has Same id and both will placed in Same Object in Python.
print(id(num2))
print(num1 is num2)  # compare both


print(num1 is not num2)  # inverse


# ---------------------------------------------------------

# """""""" $$   Membership Operator   $$ """""""" #
#  1. in
#  2. not in
# in operator check that the word/thing is available in That or not.

blog: str = """It lets you connect different apps, services, and APIs together
 without writing a lot of code. Think of it like a more flexible, 
 developer-friendly alternative to Zapier or Integromat/Make." 
"""
print("APIs" in blog)  # true
print("gulfam" in blog)  # false


print("code" not in blog)  # flase

#----------------------------------------------------------------



