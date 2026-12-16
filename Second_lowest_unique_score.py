if __name__ == '__main__':
    students = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        students.append([name, score])

    # Find the second lowest unique score
    second_lowest = sorted(set(score for name, score in students))[1]

    # Collect matching names, sort alphabetically, and print each on a new line
    result = sorted(name for name, score in students if score == second_lowest)
    for name in result:
        print(name)
