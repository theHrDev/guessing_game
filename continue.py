starting_point = int(input("Enter the starting Point: "))
ending_point = int(input("Enter the ending point: "))
skipping_num = int(input("Enter the number you want to skip: "))

while starting_point <= ending_point:
    if starting_point == skipping_num:
        starting_point += 1
        continue
    print(starting_point)
    starting_point += 1

print("Program End")