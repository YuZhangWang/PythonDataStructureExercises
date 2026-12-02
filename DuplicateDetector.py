# @author: YuZhangWang
# @date: 2022-02-13 17:32:36
# @link: https://yuzhang.wang/

# P180 6.2
def Test(Ls):
    Tem = set(Ls)
    if len(Tem) == len(Ls):
        print("False")
    else:
        print("True")


def GetTest():
    Lis = []
    Ch = input("请输入判定元素，回车表示结束:")
    while Ch != "":
        Lis.append(Ch)
        Ch = input("请输入判定元素，回车表示结束:")
    Test(Lis)


GetTest()
