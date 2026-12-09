
def what():
    cost = 0
    file = open('input.txt','r')
    while not EOFError:
        line = file.readline()
        words = line.strip()
        words_len = len(words)
        if words_len == 3:
            if words[0] == '?' and words[1] != words[2]:
                cost += 3
                ## i tried to understard by hard coding it but i was left confused

def validate(line,pattern):
    p = len(pattern)

    for i in range(len(line)):
        char = line[i]
        expected = pattern[i%p]
        if char != "?" and char != expected:
            return False
    return True

def part1():
    total = 0
    file = open('input.txt','r')
    for line in file:
        line = line.strip()
        for p_len in range(1,len(line)+1):
            pattern = ['?'] * p_len
            for p_id in range(len(pattern)):
                line_id = p_id
                while line_id < len(line):
                    if line[line_id] != '?':
                        pattern[p_id] = line[line_id]
                        break

                    line_id += p_len
            if validate(line,pattern):
                total += p_len
                break
    print(total)

part1()
#answer for Part 1 - 8073

def create_barcode():
    file = open('input.txt','r')
    barcode = "".join(line.strip() for line in file)
    return barcode
barcode = create_barcode()

def part2():
    barcode = create_barcode()
    for p_len in range(1,len(barcode)+1):
        pattern = ['?'] * p_len
        for p_id in range(len(pattern)):
            line_id = p_id
            while line_id < len(barcode):
                if barcode[line_id] != '?':
                    pattern[p_id] = barcode[line_id]
                    break

                line_id += p_len

        if validate(barcode,pattern):
            print(p_len)
            break
part2()
#Answer for part2 - 1861
