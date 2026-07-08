import threading

def EvenList(Data):
    sum = 0
    print("Even Elements :")
    for i in Data:
        if i % 2 ==0:
            print(i)
            sum = sum + i
    print("Sum of Even elements  :", sum)

def OddList(Data):
    sum = 0
    print("Odd Elements  :")
    for i in Data:
        if i % 2 != 0:
            print(i)
    print("Sum of Odd Elements :", sum)

n = int(input("Enter number of elements :"))

Data =[]

for i in range(n):
    value = int(input("Enter element :"))

    Data.append(value)

t1 = threading.Thread(target= EvenList, args =(Data,))
t2 = threading.Thread(target= OddList, args =(Data,))

t1.start()
t2.start()

t1.join()
t2.join()