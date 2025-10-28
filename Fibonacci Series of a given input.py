lv1, lv2 = 0, 1
n=int(input())
if n==1:
    print(lv1, end = " ")
elif n==2:
    print(lv1, lv2, end = " ")
else:
    print(lv1, lv2, end = " ")
    for i in range(2, n):
        t = lv1+lv2
        lv1 = lv2
        lv2 = t
        print(t, end = " ")
