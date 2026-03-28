"""
Bai 6: Doc file CSV va xu ly loi du lieu diem.
"""

import csv
import os


def tao_file_csv_mau(duong_dan):
    rows = [
        ["MaSV", "HoTen", "Diem"],
        ["SV01", "Nguyen Van A", "8.5"],
        ["SV02", "Tran Thi B", "abc"],
        ["SV03", "Le Van C", "11"],
        ["SV04", "Pham Thi D", "7.0"],
        ["SV05", "Do Van E", "-1"],
        ["SV06", "Hoang Van F", "6.5"],
    ]
    with open(duong_dan, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)


def doc_csv_kiem_tra(duong_dan):
    ds_hop_le = []
    ds_loi = []

    try:
        with open(duong_dan, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for so_dong, row in enumerate(reader, start=2):
                ma_sv = row.get("MaSV", "").strip()
                ho_ten = row.get("HoTen", "").strip()
                diem_raw = row.get("Diem", "").strip()

                try:
                    diem = float(diem_raw)
                except (ValueError, TypeError):
                    thong_bao = f"Dong {so_dong} ({ma_sv}): diem khong phai so -> {diem_raw}"
                    print(thong_bao)
                    ds_loi.append(thong_bao)
                    continue

                if diem < 0 or diem > 10:
                    thong_bao = f"Dong {so_dong} ({ma_sv}): diem ngoai khoang 0-10 -> {diem}"
                    ds_loi.append(thong_bao)
                    continue

                ds_hop_le.append((ma_sv, ho_ten, diem))

    except FileNotFoundError:
        print(f"Khong tim thay file: {duong_dan}")
    except Exception as e:
        print(f"Loi khi doc file CSV: {e}")

    return ds_hop_le, ds_loi


def tinh_diem_trung_binh(ds_hop_le):
    if not ds_hop_le:
        return 0
    tong = sum(sv[2] for sv in ds_hop_le)
    return round(tong / len(ds_hop_le), 2)


def ghi_file_loi(duong_dan, ds_loi):
    with open(duong_dan, "w", encoding="utf-8") as f:
        if not ds_loi:
            f.write("Khong co dong loi.\n")
        else:
            for dong_loi in ds_loi:
                f.write(dong_loi + "\n")


def main():
    file_csv = "diemlop.csv"
    file_loi = "loi.txt"

    if not os.path.exists(file_csv):
        tao_file_csv_mau(file_csv)

    ds_hop_le, ds_loi = doc_csv_kiem_tra(file_csv)
    diem_tb = tinh_diem_trung_binh(ds_hop_le)
    ghi_file_loi(file_loi, ds_loi)

    print("\nDanh sach dong hop le:")
    for sv in ds_hop_le:
        print(f"- {sv[0]} | {sv[1]} | {sv[2]}")

    print(f"\nDiem trung binh du lieu hop le: {diem_tb}")
    print(f"Da ghi cac dong loi vao file: {file_loi}")


if __name__ == "__main__":
    main()
