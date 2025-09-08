from threading import Thread
import  time

def fun1():
    for i in range(1,11):
        print(i)
    time.sleep(1)

def fun2():
    for i in range(100,111):
        print(i)
    time.sleep(1)
ok1=Thread(target=fun1)
ok2=Thread(target=fun2)

ok1.start()
ok2.start()

ok1.join()
ok2.join()