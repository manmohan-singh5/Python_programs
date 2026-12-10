
def sum_of_digits(n):
    return sum([int(i) for i in str(n) if int(i)%2!=0])

print(sum_of_digits(1234))
