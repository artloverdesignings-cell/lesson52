# take input from user 
rows = int(input("Enter the number of rows: "))
number = 1 # initialize number

print ("Floyd's Triangle:")
# outer loop to handle number of rows
for i in range(1, rows + 1):
    # inner loop to handle number of columns
    for j in range(1, i + 1):
        print(number, end=' ')
        number += 1 # increment number
    print() # for new line after each row