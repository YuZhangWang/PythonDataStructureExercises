# @author: YuZhangWang
# @date: 2022-02-13 17:32:36
# @link: https://yuzhang.wang/

# P180 6.5
import random


def Birthparadox():
    Times = 50
    Count = 0
    for _Index in range(Times):
        Lis = []
        for _InnerIndex in range(23):
            Lis.append(random.randint(1, 365))
        Items = set(Lis)
        if len(Items) != len(Lis):
            Count += 1
    print("至少两人生日相同的概率:{:.6f}%".format(Count / Times * 100))


Birthparadox()
