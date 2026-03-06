import threading
import time
class Account:
    def __init__(self, balance):
        self.balance = balance
    def draw(account, money):   
        with threading.Lock(): #使用锁来保护临界区，确保同一时间只有一个线程可以执行draw方法
            if account.balance >= money:
                time.sleep(0.1) #模拟网络延迟，增加线程切换的概率
                print(threading.current_thread().name, "draw", money)
                account.balance -= money
                print(threading.current_thread().name, "balance", account.balance)
            else:
                print(threading.current_thread().name, "no money")

if __name__ == "__main__":
    account = Account(1000)
    def draw_money():
        for _ in range(10):
            Account.draw(account, 100)
    t1 = threading.Thread(target=draw_money, name="t1")
    t2 = threading.Thread(target=draw_money, name="t2")
    t1.start()
    t2.start()