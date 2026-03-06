#O(n)级别的算法，适用于小规模数据，或者数据无序的情况。对于大规模有序数据，建议使用二分查找等更高效的算法。
def sequential_search(alist, item):
    pos = 0
    found = False

    while pos < len(alist) and not found:
        if alist[pos] == item:
            found = True
        else:
            pos += 1

    return found
#有序表查找
def ordered_sequential_search(alist, item):
    pos = 0
    found = False
    stop = False

    while pos < len(alist) and not found and not stop:
        if alist[pos] == item:
            found = True
        else:
            if alist[pos] > item:
                stop = True
            else:
                pos += 1

    return found

def binary_search(alist, item):
    first = 0
    last = len(alist) - 1
    found = False

    while first <= last and not found:
        midpoint = (first + last) // 2
        if alist[midpoint] == item:
            found = True
        else:
            if item < alist[midpoint]:
                last = midpoint - 1
            else:
                first = midpoint + 1

    return found   #O(log n)级别的算法，适用于大规模有序数据。对于小规模数据，或者数据无序的情况，建议使用顺序查找等更简单的算法。
#冒泡排序
def bubble_sort(alist):
    for passnum in range(len(alist)-1, 0, -1):
        for i in range(passnum):
            if alist[i] > alist[i+1]:
                temp = alist[i]
                alist[i] = alist[i+1]
                alist[i+1] = temp  #可以做链表排序，无额外存储空间开销，O(n^2)级别的算法，适用于小规模数据。对于大规模数据，建议使用更高效的排序算法，如快速排序、归并排序等。

def short_bubble_sort(alist):
    exchanges = True
    passnum = len(alist)-1
    while passnum > 0 and exchanges:#如果在某次冒泡过程中没有发生交换，说明列表已经有序，可以提前结束排序过程，节省时间。
        exchanges = False
        for i in range(passnum):
            if alist[i] > alist[i+1]:
                exchanges = True
                temp = alist[i]
                alist[i] = alist[i+1]
                alist[i+1] = temp
        passnum = passnum - 1

def selection_sort(alist):
    for fillslot in range(len(alist)-1, 0, -1):
        positionOfMax = 0
        for location in range(1, fillslot+1):
            if alist[location] > alist[positionOfMax]:
                positionOfMax = location

        temp = alist[fillslot]
        alist[fillslot] = alist[positionOfMax]
        alist[positionOfMax] = temp #逆序不交换，交换复杂度O(n)
 

def insertion_sort(alist):
    for index in range(1, len(alist)):
        currentvalue = alist[index]
        position = index

        while position > 0 and alist[position - 1] > currentvalue:
            alist[position] = alist[position - 1]
            position = position - 1

        alist[position] = currentvalue #适用于部分有序的数据，或者数据量较小的情况。对于大规模无序数据，建议使用更高效的排序算法，如快速排序、归并排序等。



 
def shellSort(alist):
    sublistcount = len(alist) // 2
    while sublistcount > 0:
        for startposition in range(sublistcount):#
            gap_insertion_sort(alist, startposition, sublistcount)
        sublistcount = sublistcount // 2 
def gap_insertion_sort(alist, start, gap):
    for i in range(start + gap, len(alist), gap):
        currentvalue = alist[i]
        position = i
        while position >= gap and alist[position - gap] > currentvalue:
            alist[position] = alist[position - gap]
            position = position - gap
        alist[position] = currentvalue 




def merge_sort(lst):
    if len(lst) <= 1:
        return lst
    mid = len(lst) // 2
    left_half = merge_sort(lst[:mid])       
    right_half = merge_sort(lst[mid:])
    merge=[]
    while left_half and right_half:
        if left_half[0] < right_half[0]:
            merge.append(left_half.pop(0))
        else:
            merge.append(right_half.pop(0))
    merge.extend(left_half)
    merge.extend(right_half)    
    return merge #O(n log n)
#快速排序,递归算法
def quick_sort(alist):
    if len(alist) <= 1:
        return alist
    else:
        pivot = alist[0]  # 选择第一个元素作为基准
        less_than_pivot = [x for x in alist[1:] if x < pivot]  # 小于基准的元素
        greater_than_pivot = [x for x in alist[1:] if x >= pivot]  # 大于等于基准的元素
        return quick_sort(less_than_pivot) + [pivot] + quick_sort(greater_than_pivot)  # 递归排序并合并结果 

# 冒泡、选择和插入排序是O(n2)的算法谢尔排序在插入排序的基础上进行了改进，采用对递增子表排序的方法，其时间复杂度可以在O(n)和O(n2)之间
# 归并排序的时间复杂度是O(nlog n)，但归并的过程需要额外存储空间
# 快速排序最好的时间复杂度是O(nlog n)，也不需要额外的存储空间，但如果分裂点偏离列表中心的话，最坏情况下会退化到O(n2)







