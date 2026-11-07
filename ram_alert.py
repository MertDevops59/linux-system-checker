import subprocess

free_output = subprocess.check_output (["free", "-b"],text=True)

satirlar = free_output.splitlines()
for satir in satirlar:
       if satir.startswith("Mem"):
           ram_bilgisi = satir.split()
           toplam_ram= int(ram_bilgisi[1])
           kullanilan_ram = int(ram_bilgisi[2])
           ram_doluluk = (kullanilan_ram / toplam_ram) * 100


if ram_doluluk <= 80:
    print ("Ram kullanımı nomal: ",ram_doluluk, "%")
else:
    print ("Ram kullanımı Yüksek ",ram_doluluk, "%")

