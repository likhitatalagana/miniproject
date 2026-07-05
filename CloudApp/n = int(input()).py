n = int(input())
arr = list(map(int, input().split()))

hash = [0] * 13
for i in range(n):
    hash[arr[i]] += 1

q = int(input())
for _ in range(q):
    number = int(input())
    print(hash[number])
