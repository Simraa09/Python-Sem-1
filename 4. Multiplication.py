# Multiplication Table
def multitable(a):
    for i in range(1, 11):
        ans = a * i
        print(a, " x ", i, " = ", ans)
multitable(5)