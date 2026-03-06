import queue
import blog_spider  # 导入之前写的爬虫模块
import time
import random
import threading

def do_crawl(url_queue: queue.Queue, html_queue: queue.Queue):
    while True:  # 无限循环，直到队列为空
        url = url_queue.get()  # 从URL队列中取出一个URL
        html = blog_spider.crawl(url)  # 调用之前的爬取函数
        html_queue.put(html)  # 将爬取到的HTML放入HTML队列
        print(threading.current_thread().name, f"crawl {url}")
        # 注意：这里有个bug，应该是print(...)
        time.sleep(random.randint(1, 2))  # 随机延迟1-2秒，避免被封

def do_parse(html_queue: queue.Queue, fout):
    while True:
        html = html_queue.get()  # 从HTML队列中取出HTML
        results = blog_spider.parse(html)  # 调用之前的解析函数
        for result in results:
            fout.write(str(result) + "\n")  # 写入文件
        print(threading.current_thread().name, f"results.size", len(results),
              "html_queue.size", html_queue.qsize())
        time.sleep(random.randint(1, 2))  # 随机延迟
if __name__ == "__main__":
    # 创建两个队列
    url_queue = queue.Queue()  # 存放待爬取的URL
    html_queue = queue.Queue()  # 存放爬取到的HTML内容
    
    # 将blog_spider中所有URL放入队列
    for url in blog_spider.urls:
        url_queue.put(url)

    # 启动3个爬取线程（注意：函数名应该是do_crawl不是do_craw）
    for idx in range(3):
        t = threading.Thread(target=do_crawl, args=(url_queue, html_queue),
                             name=f"crawl{idx}")  # 线程名为crawl0, crawl1, crawl2
        t.start()

    # 打开输出文件
    fout = open("02.data.txt", "w")
    
    # 启动2个解析线程
    for idx in range(2):
        t = threading.Thread(target=do_parse, args=(html_queue, fout),
                             name=f"parse{idx}")  # 线程名为parse0, parse1
        t.start()        