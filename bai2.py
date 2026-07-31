def tinh_tien_thua(gia_sp, tien_khach_tra):
    menh_gia = [20, 10, 5, 2, 1]
    tien_thua = tien_khach_tra - gia_sp
    if tien_thua < 0:
        return "Khách đưa thiếu tiền!"
    elif tien_thua == 0:
        return 0
    tong_so_to = 0
    chi_tiet = {}
    for denom in menh_gia:
        so_to = tien_thua // denom  
        if so_to > 0:
            chi_tiet[denom] = so_to
            tong_so_to += so_to
            tien_thua %= denom      
    print("Chi tiết các tờ tiền trả lại:")
    for denom, count in chi_tiet.items():
        print(f"- {count} tờ {denom} nghìn đồng")
    return tong_so_to
gia, khach_tra = map(int, input("Nhập giá sản phẩm và tiền khách trả (ví dụ: 42 100): ").split())
ket_qua = tinh_tien_thua(gia, khach_tra)
print("Tổng số tờ tiền ít nhất cần trả:", ket_qua)