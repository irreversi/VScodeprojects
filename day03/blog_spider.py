#在无序表或者有序表上的顺序查找，其时间复杂度为O(n)
# 在有序表上进行二分查找，其最差复杂度为O(log n)
# 散列表可以实现常数级时间的查找
# 完美散列函数作为数据一致性校验，应用很广
# 区块链技术是一种去中心化的分布式数据库，通过“工作量证明”机制来维持运行

import requests
from bs4 import BeautifulSoup
urls = [
    f"https://www.cnblogs.com/#p{page}"
    for page in range(1, 51)
]
# print(urls)
def craw(url):
    r = requests.get(url)
    return r.text
def parse(html):
    #class="post-item-title"
    soup = BeautifulSoup(html, "html.parser")
    links = soup.find_all("a", class_="post-item-title")
    return [(link.get("href"),link.get_text()) for link in links]

if __name__ == "__main__":
    for result in parse(craw(urls[0])):
        print(result)