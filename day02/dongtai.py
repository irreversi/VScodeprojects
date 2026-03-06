#动态规划
def dpMakeChange(coinValueList, change, minCoins, coinsUsed=None):
    """Return minimum coins required and optionally fill coinsUsed table.

    coinValueList -- list of denominations
    change        -- target amount
    minCoins      -- list of length change+1 for DP memo
    coinsUsed     -- optional list to record last coin used for each amount
    """
    # allocate coinsUsed if not provided
    if coinsUsed is None:
        coinsUsed = [0] * (change + 1)

    # 从1分开始到change逐个计算最少硬币数
    for cents in range(1, change + 1):
        # 1．初始化一个最大值
        coinCount = cents
        newCoin = 1
        #2．减去每个硬币，向后查最少硬币数，同时记录总的最少数
        for j in [c for c in coinValueList if c <= cents]:#列表推导式
            if minCoins[cents - j]+1 < coinCount :
                coinCount = minCoins[cents - j]+1
                newCoin = j
        #3．得到当前最少硬币数，记录到表中
        minCoins[cents] = coinCount#返回最后一个结果
        coinsUsed[cents] = newCoin#记录当前最优解的最后一个硬币
    return minCoins[change]

def printCoins(coinsUsed, change):
    """Print the coins used to make `change` using the coinsUsed table."""
    coin = change
    while coin > 0:
        thisCoin = coinsUsed[coin]
        print(thisCoin)
        coin -= thisCoin
if __name__ == '__main__':
    amnt = 63
    clist = [1, 5, 10, 21, 25]
    coinsUsed = [0] * (amnt + 1)
    coinCount = [0] * (amnt + 1)
    print("Making change for", amnt, "requires")
    print(dpMakeChange(clist, amnt, coinCount, coinsUsed), "coins")
    print("They are:")
    printCoins(coinsUsed, amnt)
    print("The coinsUsed list is as follows:")
    print(coinsUsed)
