n=int(input("Nhap gia tri n:"))
x=int(input("Nhap gia tri x:"))
def tinh_da_thuc(x, he_so):
    tong = 0
    n = len(he_so)
    for i in range(n):
        mu = n - i
        tong += he_so[i] * (x ** mu)
    return tong
