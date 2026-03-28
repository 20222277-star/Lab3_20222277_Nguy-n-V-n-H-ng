"""
Bai 5: Doc file van ban va thong ke du lieu sinh vien.
"""

import os


def tao_file_sinhvien(duong_dan):
    du_lieu_mau = [
        "SV01,Nguyen Van A,8.5",
        "SV02,Tran Thi B,6.0",
        "SV03,Le Van C,4.5",
        "SV04,Pham Thi D,9.0",
        "SV05,Do Van E,5.0",
    ]
    with open(duong_dan, "w", encoding="utf-8") as f:
        f.write("\n".join(du_lieu_mau))


def doc_danh_sach_sinh_vien(duong_dan):
    ds_sv = []
    try:
        with open(duong_dan, "r", encoding="utf-8") as f:
            for so_dong, dong in enumerate(f, start=1):
                dong = dong.strip()
                if not dong:
                    continue
                phan_tu = dong.split(",")
                if len(phan_tu) != 3:
                    print(f"Bo qua dong {so_dong} do sai dinh dang: {dong}")
                    continue

                ma_sv = phan_tu[0].strip()
                ho_ten = phan_tu[1].strip()
                diem = float(phan_tu[2].strip())
                ds_sv.append((ma_sv, ho_ten, diem))
    except FileNotFoundError:
        print(f"Khong tim thay file: {duong_dan}")
    except ValueError as e:
        print(f"Loi chuyen doi diem: {e}")
    except Exception as e:
        print(f"Loi khi doc file: {e}")
    return ds_sv


def thong_ke(ds_sv):
    so_luong = len(ds_sv)
    if so_luong == 0:
        return 0, 0, 0, 0

    tong_diem = sum(sv[2] for sv in ds_sv)
    diem_tb = round(tong_diem / so_luong, 2)
    so_dat = sum(1 for sv in ds_sv if sv[2] >= 5)
    so_khong_dat = so_luong - so_dat
    return so_luong, diem_tb, so_dat, so_khong_dat


def ghi_bao_cao(duong_dan, so_luong, diem_tb, so_dat, so_khong_dat):
    with open(duong_dan, "w", encoding="utf-8") as f:
        f.write("BAO CAO THONG KE SINH VIEN\n")
        f.write(f"So luong sinh vien: {so_luong}\n")
        f.write(f"Diem trung binh: {diem_tb}\n")
        f.write(f"So sinh vien dat (>=5): {so_dat}\n")
        f.write(f"So sinh vien khong dat (<5): {so_khong_dat}\n")


def main():
    file_input = "sinhvien.txt"
    file_output = "baocao.txt"

    if not os.path.exists(file_input):
        tao_file_sinhvien(file_input)

    ds_sv = doc_danh_sach_sinh_vien(file_input)
    so_luong, diem_tb, so_dat, so_khong_dat = thong_ke(ds_sv)
    ghi_bao_cao(file_output, so_luong, diem_tb, so_dat, so_khong_dat)

    print("Danh sach sinh vien doc tu file:")
    for sv in ds_sv:
        print(f"- {sv[0]} | {sv[1]} | {sv[2]}")
    print(f"\nDa ghi bao cao vao file: {file_output}")


if __name__ == "__main__":
    main()
