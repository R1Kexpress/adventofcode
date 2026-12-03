import os

##Part One

def find_repeated():
    lines = open("input.txt").read().splitlines()
    return(max(set(lines), key = lines.count))

def find_high():
    file = open('input.txt','r')
    high= 0
    for line in file:
        if int(line) > high:
            high = int(line)
    return high

def remove_num(text):
    file = open('input.txt','r')
    new_file= open('temp.txt', 'w')
    for line in file:
        if text not in line.strip('\n'):
            new_file.write(line)
    file.close()
    new_file.close()
    os.replace('temp.txt', 'input.txt')

high1 = int(find_repeated())
remove_num(str(high1))
high2 =int(find_repeated())
remove_num(str(high2))
high3 =int(find_repeated())
remove_num(str(high3))
print(high1,high2,high3)
print(high1 * high2 * high3)

##Answer 
#590 655 535
#206750750

##Part Two

def find_least():
    lines = open("input.txt").read().splitlines()
    return(min(set(lines), key = lines.count))
low1 = int(find_least())
remove_num(str(low1))
low2 =int(find_least())
remove_num(str(low2))
low3 =int(find_least())
remove_num(str(low3))
print(low1,low2,low3)
print(low1 * low2 * low3)

##Answer
#409 424 145
#25145320