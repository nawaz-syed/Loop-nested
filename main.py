#python program to print a star pattern based on the number of rows specified
#get the number of rows from the user
n = int(input("enter the number of rows :"))
# outer loop for each row
for i in range(1, n+1):
    # inner loop for printing stars in each row
    for j in range(i):
        # priint star, end with space instead of th enew line
        print("ok", end=" ")
    # after each row, print a new line
    print()