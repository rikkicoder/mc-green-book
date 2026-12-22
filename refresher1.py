def sum_to_100():
    ans = 0
    for num in range(101):
        ans += num
    return ans

def fb():
    for i in range(1,101):
        if i % 15 == 0:
            print('FizzBuzz')
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else :
            print(i)
    return None

def is_prime(n):
    if n < 2 :
        return False
    for i in range (2,int(n**0.5)+2):
        if n % i == 0:
            return False
    return True

def count_heads(flips):
    ans = 0
    for c in flips:
        if c == "H":
            ans += 1
    return f"heads : {ans} of {len(flips)}"

def countletters(di):
    counts = {}
    for c in di.lower():
        counts[c] = 0
    for c in di.lower():
        counts[c] += 1
    return counts


print(sum_to_100())
fb()
lists = [i for i in range(1,30) if is_prime(i)]
print (lists)
print(count_heads(["H","T","H","T","H","T","H"]))
print(countletters("Mississippi"))


