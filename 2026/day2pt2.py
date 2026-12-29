from sys import argv

def sortInput(inp: str):
    numR = inp.count('r')
    numO = inp.count('o')
    numY = inp.count('y')
    numG = inp.count('g')
    numB = inp.count('b')
    numV = inp.count('v')
    ret=('r'*numR+('v'*numV)+('b'*numB)+('g'*numG)+('y'*numY)+('o'*numO))
    print(ret)
    return ret

def calc_distance(cur: str, dest: str, check_against: str = 'roygbvroygbv'):
    place_in_check_against = check_against.find(cur)
    j = check_against[place_in_check_against + 1:].find(dest)
    return j + 1

def evaluate_program(p: str):
    total = 0
    s = 'r' + p
    for i in range(0, len(s) - 1):
        total += calc_distance(s[i], s[i + 1])
    return total

if __name__ == '__main__':
    file = open(argv[1], 'rt')
    puzzleInput = file.readlines()[0]
    print(sortInput(inp=puzzleInput))
    print(evaluate_program(sortInput(inp=puzzleInput)))
