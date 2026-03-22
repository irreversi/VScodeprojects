import concurrent.futures 
import blog_spider

with concurrent.futures.ThreadPoolExecutor() as pool:
    htmls = pool.map(blog_spider.craw, blog_spider.urls)  # map函数会将blog_spider.craw函数应用到blog_spider.urls中的每个URL上，并返回一个迭代器，迭代器中的每个元素都是对应URL的HTML内容
    htmls = list(zip(blog_spider.urls, htmls))  # 将迭代器转换为列表，以便后续处理
    for url, html in htmls :
        print(url, len(html) )
    print ( "craw over")


with concurrent.futures.ThreadPoolExecutor() as pool:#使用ThreadPoolExecutor创建一个线程池，并将其赋值给变量pool
    futures = {}
    for url, html in htmls :
        future = pool .submit(blog_spider.parse, html)
        futures [future] = url
    #for future, url in futures.items():
    #    print(url, future.result() )
    for future in concurrent.futures.as_completed(futures) :
        url = futures [future]
    print(url, future.result())
