# cook your dish here
t = int(input())

for _ in range(t):
    J = input().strip()
    S = input().strip()

    jewels = set(J)
    count = 0

    for stone in S:
        if stone in jewels:
            count += 1

    print(count)