# from life import will to live
# Part 1
def help():
    pattern = "roygbv"
    current = "r"
    cost = 0
    file = open("input.txt","r")
    line = file.readline().strip()
    file.close()
    for color in line:
        check = pattern.index(color) - pattern.index(current)
        if check <= 0:
            check += len(pattern)
        cost += check
        current = color
    print(cost)
help()
# Answer - 3397
#Part 2
#I am a bit confused at 11:36 PM on this December night. 