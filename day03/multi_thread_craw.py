import blog_spider
import threading
import time

def single_thread():
    print("single_thread start")
    for url in blog_spider.urls :
        blog_spider.craw(url)   
def multi_thread():
    threads = []
    for url in blog_spider.urls:
        threads . append(
            threading .Thread(target=blog_spider.craw, args=(url, ))#创建线程对象，target指定线程要执行的函数，args指定函数的参数，注意args必须是一个元组，即使只有一个参数也要加逗号
        )
    for thread in threads :
        thread .start()
    for thread in threads:
        thread .join()

if __name__ == "__main__":
    start_time = time.time()
    single_thread()
    print("single_thread cost", time.time() - start_time, "seconds")
    start_time = time.time()
    multi_thread()
    print("multi_thread cost", time.time() - start_time, "seconds")

