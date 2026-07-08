import threading

def Samll(S):
    count = 0

    for ch in S:
        if ch.islower():
            count = count + 1

    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)
    print("Small letters :", count)


def Capital(S):
    count = 0

    for ch in S:
        if ch.isupper():
            count = count + 1

    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)
    print("Capital letters :", count)



def Digits(S):
    count = 0

    for ch in S:
        if ch.isdigit():
            count = count + 1

    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)
    print("Digits letters :", count)

str1 = input("Enter String :")

t1 = threading.Thread(target=Samll, args=(str1,), name ="Small")
t2 = threading.Thread(target=Capital, args=(str1,), name ="Capital")
t3 = threading.Thread(target=Digits, args=(str1,), name ="Digits")


t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()