import threading

def EvenFactor(No):
    sum = 0
    print("Even Factors :")
    for i in range(1, No + 1):
        if No % i == 0 and i % 2 == 0 :
            print(i)
            sum = sum + i
    print("Sum of Even Factors :", sum)

def OddFactor(No):
    sum = 0
    print("Odd Factors :")
    for i in range(1, No + 1):
        if No % i  == 0 and i % 2 != 0:
            print(i)
            sum = sum + i
    print("sum of Odd Factors :", sum)

No =int(input("Enter number :"))

t1 = threading.Thread(target= EvenFactor , args=(No, ))
t2 = threading.Thread(target= OddFactor , args=(No,))

t1.start()
t2.start()

t1.join()
t2.join()

print("Exit from main")

 