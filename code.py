def add_one(a):
    num = int("".join(map(str,a)))
    num = num + 1
    return list(map(int,str(num)))

print(add_one([1,2,3]))