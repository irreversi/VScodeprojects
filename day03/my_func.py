def my_func(a,b):
    do_craw(a,b)

import threading
t = threading.Thread(target=my_func, args=(100,200))
t.start()
t.join()#等待线程t执行完毕后再继续执行后续代码

