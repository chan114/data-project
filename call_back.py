def callback(num):
    #global count
    num -= 1
    if num == 0:
        print("count reached zero. stoping execution.")
        return
    print("callback function executed. count", num)
    callback(num)

callback(3)

def add_numbers(num):
    if num <=1:
        return 1
    else:
        return num + add_numbers(num - 1)
print(add_numbers(10))

def add_numbers(start,end):
    foo = start + end
    bar = foo * end
    woo = bar / 2
    print("woo",woo)

add_numbers(1,10000000)

def add_numbers(start,end):
    if end <= start:
        return 1
    return end + add_numbers(start,end-1)
print(add_numbers(1,10))

def factorial(n):
    if n <= 1:
        return 1
    print("n:",n)
    foo = factorial(n - 1)
    print("n:",n)
    return n * foo
print(factorial(5))

def countdown(n):
    if n <= 0:
        print("발사!!")
        return
    print(n)
    countdown(n - 1)
countdown(5)

def print_stars(n):
    if n <= 0:
        return
    print_stars(n - 1)
    print("*" * n)

print_stars(5)

def gugu(dan, num):
    if num > 9:
        return

    print(f"{dan} * {num} = {dan * num}")
    gugu(dan, num + 1)

gugu(2, 1)
