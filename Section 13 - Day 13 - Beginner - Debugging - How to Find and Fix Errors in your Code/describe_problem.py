def my_function():
    for i in range(1, 20):
        if i == 20:
            print("You got it")


my_function()

# Describe the Problem - Write your answers as comments:
# 1. What is the for loop doing?
#    - The loop is running using a range function with starting from 1 to 20
# 2. When is the function meant to print "You got it"?
#    - Function meant to print "You got it" when i reaches 20
# 3. What are your assumptions about the value of i?
#    - the variable i in the for loop never reaches the 20 because of how range function works where the stop is defined as 20 meaning that range will only reach up until 19.
