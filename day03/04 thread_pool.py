import concurrent.futures
import blog_spider

with concurrent.futures.ThreadPoolExecutor() as pool:
    htmls = pool.map(blog_spider.craw, blog_spider.urls)  # map函数会将blog_spider.craw函数应用到blog_spider.urls中的每个URL上，并返回一个迭代器，迭代器中的每个元素都是对应URL的HTML内容

