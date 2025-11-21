#program pajakku 

def hitung_pph_21():
    """Kalkulator PPh Pasal 21 Karyawan Tetap"""
    print("==============================================")
    print("   KALKULATOR PPh PASAL 21 KARYAWAN TETAP   ")
    print("==============================================")
    
    #input penghasilan bruto
    try:
        gaji_pokok = float(input("Masukkan Gaji pokok bulanan (Rp): "))
        iuran_dasar = gaji_pokok
        tunjangan_tetap = float(input("Masukkan total tunjangan bulanan (Rp): "))
        tunjangan_lainnya = float(input("Masukkan total tunjangan lainnya bulanan (Rp, jika tidak diisi 0): "))
        honorarium_imbalan_lainnya = float(input("Masukkan total honorarium/imbalan lainnya bulanan (Rp, jika tidak diisi 0): "))
        premi_jkk_jkm = (0.0024 * iuran_dasar) + (0.0030 * iuran_dasar)
        bonus_bulanan = float(input("Masukkan total bonus bulanan (Rp, jika tidak diisi 0): "))   
        bonus_tahunan = float(input("Masukkan total bonus Tahunan (Rp, jika tidak diisi 0): "))
        
     
    except ValueError:
        
        print("input harus berupa angka. Silakan coba lagi.")
        return
    
    #PENGHITUNGAN PENGHASILAN BRUTO
    penghasilan_bruto_sebulan = gaji_pokok + tunjangan_tetap + tunjangan_lainnya + honorarium_imbalan_lainnya + premi_jkk_jkm + bonus_bulanan
    
    #input pengurangan dan iuran
    
    biaya_jabatan = 0.05 * penghasilan_bruto_sebulan
    if biaya_jabatan > 500000:
        biaya_jabatan = 500000
    
    try:
        iuran_jht_pensiun = (0.02 * iuran_dasar) + (0.01 * iuran_dasar)
    except ValueError:
        print("input harus berupa angka. Silakan coba lagi.")
        return
    
    #PENGHITUNGAN PENGURANGAN SEBULAN
    total_pengurangan = biaya_jabatan + iuran_jht_pensiun
    
 
    
    #PENGHASILAN NETO
    penghasilan_neto_sebulan = penghasilan_bruto_sebulan - total_pengurangan 
    penghasilan_neto_setahun = (penghasilan_neto_sebulan * 12) + bonus_tahunan
    
    #input status PTKP
    print("----- STATUS PTKP (PENGHASILAN TIDAK KENA PAJAK) -----")
    status = input("Masukkan status (TK/K): ").upper()  # ini yang dimasukkan ke logbox ai nya
    
    try: 
        jumlah_tanggungan = int(input("Masukkan jumlah tanggungan (0-3): "))
    except ValueError:
        print("Jumlah tanggungan harus berupa angka 0-3.")
        return
    
    #PTKP (PENGHASILAN TIDAK KENA PAJAK) 
    
    ptkp_dasar = 54000000
    if status == 'K':
        ptkp_tambahan_kawin = 4500000
    else:
        ptkp_tambahan_kawin = 0
        
    ptkp_tanggungan = min(jumlah_tanggungan, 3) * 4500000
    
    ptkp = ptkp_dasar + ptkp_tambahan_kawin + ptkp_tanggungan
    
    #PKP (PENGHASILAN KENA PAJAK)
    
    pkp = penghasilan_neto_setahun - ptkp 
    
    if pkp < 0:
        pkp = 0
    else:
        pkp = int(pkp/1000) * 1000
        
    #TARIF PAJAK TAHUNAN PROGRESIF (LAPISAN)
    
    pph_21_setahun = 0
    sisa_pkp = pkp
    pkp_kena_pajak = pkp 
    
    batas_l1 = 60000000
    if sisa_pkp > 0:
        pkp_l1 = min(sisa_pkp, batas_l1)
        pph_21_setahun += 0.05 * pkp_l1
        sisa_pkp -= pkp_l1
        
    # Lapisan 2: 15% (Rp 60.000.001 s/d Rp 250.000.000)
    batas_l2 = 250000000
    if sisa_pkp > 0:
        pkp_l2 = min(sisa_pkp, batas_l2 - batas_l1)
        pph_21_setahun += 0.15 * pkp_l2
        sisa_pkp -= pkp_l2
        
    # Lapisan 3: 25% (Rp 250.000.001 s/d Rp 500.000.000)
    batas_l3 = 500000000
    if sisa_pkp > 0:
        pkp_l3 = min(sisa_pkp, batas_l3 - batas_l2)
        pph_21_setahun += 0.25 * pkp_l3
        sisa_pkp -= pkp_l3

    # Lapisan 4: 30% (Rp 500.000.001 s/d Rp 5.000.000.000)
    batas_l4 = 5000000000
    if sisa_pkp > 0:
        pkp_l4 = min(sisa_pkp, batas_l4 - batas_l3)
        pph_21_setahun += 0.30 * pkp_l4
        sisa_pkp -= pkp_l4
        
    # Lapisan 5: 35% (Di atas Rp 5.000.000.000)
    if sisa_pkp > 0:
        pph_21_setahun += 0.35 * sisa_pkp    


    #PPh 21 BULANAN
    pph_21_sebulan = pph_21_setahun / 12
    
    if pph_21_sebulan < 0:
        pph_21_sebulan = 0
        
        
    #OUTPUT HASIL PERHITUNGAN
    print("==============================================")
    print("           --- HASIL PERHITUNGAN ---          ")
    print("==============================================")
    print(f"Gaji pokok bulanan      : Rp {gaji_pokok:,.2f}")
    print(f'premi JKK dan JKM bulanan : Rp {premi_jkk_jkm:,.2f}')
    print(f"penghasilan bruto bulanan   : Rp {penghasilan_bruto_sebulan:,.2f}")
    print(f"penghasilan neto bulanan  : Rp {penghasilan_neto_sebulan:,.2f}")
    print(f"iuran karyawan bulanan : Rp {iuran_jht_pensiun:,.2f}")
    print(f"biaya jabatan : Rp {biaya_jabatan:,.2f}")
    print(f"Penghasilan bruto setahun : Rp {penghasilan_bruto_sebulan * 12:,.2f}")
    print(f"Penghasilan neto setahun  : Rp {penghasilan_neto_setahun:,.2f}")
    print(f"Total PTKP ({status}/{jumlah_tanggungan}): Rp {ptkp:,.2f}")
    print(f"Penghasilan Kena Pajak (PKP): Rp {pkp_kena_pajak:,.2f}")           
    print("----------------------------------------------")
    print(f"PPh Pasal 21 Terutang Setahun: Rp {pph_21_setahun:,.2f}")
    print(f"PPh Pasal 21 Dipotong Sebulan: **Rp {pph_21_sebulan:,.2f}**")
    print("==============================================")


hitung_pph_21()
    


