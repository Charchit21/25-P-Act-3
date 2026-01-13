# Program to find the number of bits present of bits in a number

# unctions taking our number as input
def numberOfBits(n):

    #Count variable as 0
    count = 0

    # Right shift the number till it becomes 0
    while(n):
        count += 1
        n>>= 1

    return count

number = int(input("Enter your number : "))
print("Total bits : ",numberOfBits(number))