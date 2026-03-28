"""
Bai 1: Quan ly danh sach diem sinh vien bang list va tuple.
Moi sinh vien duoc luu duoi dang tuple: (ma_sv, ho_ten, diem)
"""


def main():
    danh_sach_sv = [
        ("SV001", "Nguyen Van An", 8.5),
        ("SV002", "Tran Thi Binh", 7.0),
        ("SV003", "Le Quoc Cuong", 9.2),
        ("SV004", "Pham Minh Duc", 6.8),
        ("SV005", "Vo Thu Ha", 8.0),
        ("SV006", "Doan Gia Huy", 7.6),
        ("SV007", "Bui Thanh Long", 8.9),
        ("SV008", "Nguyen Ngoc Mai", 5.9),
    ]

    print("1) Toan bo danh sach sinh vien:")
    for sv in danh_sach_sv:
        ma_sv, ho_ten, diem = sv
        print(f"- {ma_sv} | {ho_ten} | {diem}")

    sv_diem_max = danh_sach_sv[0]
    for sv in danh_sach_sv[1:]:
        if sv[2] > sv_diem_max[2]:
            sv_diem_max = sv
    print("\n2) Sinh vien co diem cao nhat:")
    print(f"- {sv_diem_max[0]} | {sv_diem_max[1]} | {sv_diem_max[2]}")

    tong_diem = 0
    for sv in danh_sach_sv:
        tong_diem += sv[2]
    diem_trung_binh = tong_diem / len(danh_sach_sv)
    print(f"\n3) Diem trung binh ca lop: {diem_trung_binh:.2f}")

    print("\n4) Danh sach sinh vien co diem >= 8:")
    for sv in danh_sach_sv:
        if sv[2] >= 8:
            print(f"- {sv[0]} | {sv[1]} | {sv[2]}")


if __name__ == "__main__":
    main()
