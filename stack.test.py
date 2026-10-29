# index  0     1    2    3    4
stack = [None,None,None,None,None]
top = -1

def init_stack(size):
    global stack, top
    stack = [None] * size
    top = -1

init_stack(7)

def print_stack():
    print("=== 스택 상태 ===")
    for i in range(len(stack) -1,-1,-1):
        print(stack[i])

def push(data):
    global top
    top += 1
    stack[top] = data

init_stack(7)

push("커피")
push("녹차")
push("꿀물")
push("레몬차")
push("밀크티")
push("오렌지 주스")
push("레몬차")

print_stack()

data = stack[top]
stack[top] = None
top -= 1
print("Pop된 데이터: " + str(data))

print("=== 스택 상태 ===")
for i in range(len(stack)-1,-1,-1) :
    print(stack[i])