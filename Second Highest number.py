if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    unique_sorted=sorted(set(arr))
    second_max=unique_sorted[-2]
    print(second_max)
