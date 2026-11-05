def init_queue(size):
    global print_q, front ,rear
    print_q = [None] * size
    front = -1
    rear = -1
    return print("큐 초기화 완료! 큐의 크기:" + str(size))

def enqueue(data):
    global rear
    rear += 1
    print_q[rear] = data
    print("현재 rear: " + str(rear))

def dequeue():
    global rear

def dequeue():
    global front
    front += 1
    temp = print_q[front]
    print_q[front] = None
    return temp

def is_queue_empty():
    global front , rear
    front += 1
    temp = print_q[front]
    print_q[front] = None
    return temp

def print_queue():
    print("===큐 상태===")
    for i in range (len(print_q)):
        print(print_q[i])
    print("==============")

init_queue(5)
enqueue("커피")
enqueue("우유")
enqueue("주스")
print_queue()

dequeue()
print_queue()
foo = dequeue()
print(foo)