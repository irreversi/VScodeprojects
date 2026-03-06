# recMC	从不记笔记，同一个问题反复问人	极慢（指数级）
# recDC	记笔记，问过的问题再也不问第二遍	极快（线性级）
# 普通递归版：无缓存，大量重复计算
def recMC(coinValueList, change):
    minCoins = change  # 初始化最少硬币数为金额本身（全用1元）
    if change in coinValueList:  # 基本条件：金额正好是硬币面额，返回1
        return 1
    else:
        # 遍历所有小于等于当前金额的硬币
        for i in [c for c in coinValueList if c <= change]:
            # 递归计算子问题：当前硬币 + 剩余金额的最少硬币数
            numCoins = 1 + recMC(coinValueList, change - i)
            if numCoins < minCoins:  # 更新最少硬币数
                minCoins = numCoins
    return minCoins

# 记忆化递归版：带缓存，避免重复计算
def recDC(coinValueList, change, knownResults):
    minCoins = change  # 初始化最少硬币数
    if change in coinValueList:  # 基本条件：金额正好是硬币面额
        knownResults[change] = 1  # 记录结果到缓存表
        return 1
    elif knownResults[change] > 0:  # 查表：如果已计算过，直接返回
        return knownResults[change]
    else:
        for i in [c for c in coinValueList if c <= change]:
            numCoins = 1 + recDC(coinValueList, change - i, knownResults)
            if numCoins < minCoins:
                minCoins = numCoins
        knownResults[change] = minCoins  # 记录当前金额的最优解到缓存
    return minCoins

# 测试：注意recMC计算63会极慢，建议先测试小金额如11
# print(recMC([1,5,10,25], 11))  # 结果3，但递归次数多
print(recDC([1,5,10,25], 63, [0]*64))  # 结果6，快速返回