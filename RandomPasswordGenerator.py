# @author: YuZhangWang
# @date: 2022-02-13 17:32:36
# @link: https://yuzhang.wang/

# P180 6.1
import random


def Ranpass():
    Text = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ123456789"
    L = list(Text)
    T = 0
    print("生成的密码是:")
    while T < 10:
        Pwd = ""
        for _Index in range(8):
            Pwd += L[random.randint(0, len(L) - 1)]
        print("{}".format(Pwd))
        T = T + 1
    print("输出结束")


Ranpass()
