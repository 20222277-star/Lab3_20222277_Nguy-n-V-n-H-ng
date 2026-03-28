"""
Bai 4: Xu ly du lieu sinh vien bang ham.
"""


def nhap_danh_sach():
    # De de test, dung du lieu mau. Co the doi sang input() neu can nhap tay.
    return [
        ("SV001", "Nguyen Van An", 8.5),
        ("SV002", "Tran Thi Binh", 7.0),
        ("SV003", "Le Quoc Cuong", 9.2),
        ("SV004", "Pham Minh Duc", 6.8),
        ("SV005", "Vo Thu Ha", 8.0),
    ]


def tinh_diem_trung_binh(ds):
    if not ds:
        return 0
    tong = 0
    for sv in ds:
        tong += sv[2]
    return round(tong / len(ds), 2)


def tim_sv_max(ds):
    if not ds:
        return None
    sv_max = ds[0]
    for sv in ds[1:]:
        if sv[2] > sv_max[2]:
            sv_max = sv
    return sv_max


def xep_loai(diem):
    if diem >= 8:
        return "A"
    if diem >= 6.5:
        return "B"
    if diem >= 5:
        return "C"
    return "F"


def in_bao_cao(ds):
    print("BAO CAO TONG HOP SINH VIEN")
    print("-" * 50)
    for ma_sv, ho_ten, diem in ds:
        print(f"{ma_sv} | {ho_ten} | Diem: {diem} | Xep loai: {xep_loai(diem)}")

    dtb_lop = tinh_diem_trung_binh(ds)
    sv_max = tim_sv_max(ds)
    print("-" * 50)
    print(f"Diem trung binh ca lop: {dtb_lop}")
    if sv_max:
        print(f"Sinh vien diem cao nhat: {sv_max[0]} - {sv_max[1]} ({sv_max[2]})")


def main():
    ds_sv = nhap_danh_sach()
    in_bao_cao(ds_sv)


if __name__ == "__main__":
    main()
