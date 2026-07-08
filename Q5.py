import threading

def Display1():
    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)

    for i in range(1, 50):
        print(i)

def Display2():
    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)

    for i in range(49, 0, -1):
        print(i)

t1= threading.Thread(target=Display1, name="Thread1")
t2= threading.Thread(target= Display2, name="Thread")

t1.start()
t1.join()

t2.start()
t2.join()


