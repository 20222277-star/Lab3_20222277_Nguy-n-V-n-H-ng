"""
Bai 2: Thong ke du lieu bang dict va set.
"""


def main():
    du_lieu = ["Python", "CSDL", "Python", "Java", "CSDL", "AI", "Python"]
    print("Du lieu ban dau:", du_lieu)

    mon_khong_trung = set(du_lieu)
    print("\n1) Mon hoc sau khi loai trung lap:", mon_khong_trung)

    dem_mon = {}
    for mon in du_lieu:
        if mon in dem_mon:
            dem_mon[mon] += 1
        else:
            dem_mon[mon] = 1
    print("\n2) So lan xuat hien tung mon:", dem_mon)

    mon_max = None
    so_lan_max = 0
    for mon, so_lan in dem_mon.items():
        if so_lan > so_lan_max:
            mon_max = mon
            so_lan_max = so_lan
    print(f"\n3) Mon duoc dang ky nhieu nhat: {mon_max} ({so_lan_max} lan)")

    ket_qua_sap_xep = sorted(dem_mon.items(), key=lambda x: x[1], reverse=True)
    print("\n4) Ket qua dem giam dan theo so lan:")
    for mon, so_lan in ket_qua_sap_xep:
        print(f"- {mon}: {so_lan}")


if __name__ == "__main__":
    main()
