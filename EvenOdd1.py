#even odd thread

import threading


def Even():
    print("Even Numbers :")
    for i in range(3, 20 , 2):
        print(i)

def odd():
    print("Odd Numbres :")
    for i in range(2, 19, 2):
        print(i)

t1 = threading.therad(target=Even)
t2 = threading.thread(target=odd)

t1.start()
t2.start()

t1.join()
t2.join()