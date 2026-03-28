"""
Bai 3: Su dung list comprehension va dict comprehension.
"""


def xep_loai(diem):
    if diem >= 8:
        return "A"
    if diem >= 6.5:
        return "B"
    if diem >= 5:
        return "C"
    return "F"


def main():
    diem_mau = [7.5, 8.0, 4.5, 9.0, 6.0, 5.5, 8.5, 3.0]

    diem_dat = [d for d in diem_mau if d >= 5]
    binh_phuong_diem_dat = [d**2 for d in diem_mau if d >= 5]
    xep_loai_theo_stt = {i + 1: xep_loai(d) for i, d in enumerate(diem_mau)}

    print("Danh sach diem goc:", diem_mau)
    print("1) Danh sach diem dat (>=5):", diem_dat)
    print("2) Binh phuong cac diem dat:", binh_phuong_diem_dat)
    print("3) Tu dien xep loai theo so thu tu sinh vien:")
    for stt, loai in xep_loai_theo_stt.items():
        print(f"- SV{stt}: {loai}")


if __name__ == "__main__":
    main()
