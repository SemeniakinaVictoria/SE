def fib_series(n):
    series = [0, 1]
    for i in range(2, n):
        series.append(series[i-1] + series[i-2])
    return series[:n]

n = int(input("Скільки чисел Фібоначчі вивести: "))
print("Послідовність Фібоначчі:", fib_series(n))
