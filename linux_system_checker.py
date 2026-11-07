
import subprocess

def run_cmd(komut):
    result = subprocess.run (komut, capture_output=True, text=True)
    return result.stdout.strip()

hostname = run_cmd(["hostname"])
username = run_cmd(["whoami"])
files    = run_cmd(["ls","-al"])
uptime   = run_cmd(["uptime"])
disk     = run_cmd(["df","-h"])
ps_kontrol = run_cmd(["ps","-u","mert","-o","pid,comm,%cpu,%mem"])


ram      = run_cmd(["free","-h"])

print ("========================== LİNUX SYSTEM CEHCKER ===========================")
print ("UserName:",username,"\nHostName:",hostname,"\nUpTime:",uptime,"\nRam:",ram,"\nDisk:",disk,"\nFiles:",files)
print ("============================================================================")
print ("\n\n\n",ps_kontrol)
print ("============================================================================")

disk_kok = run_cmd(["df" ,"-h" ,"/"])

Parçalar = disk_kok.split()
for Parca in Parçalar:
    if "%" in Parca:
        if Parca[:-1].isdigit():
            DiskDoluluk = int(Parca.strip("%"))



if DiskDoluluk >= 80:
    print ("Disk Disk Dolmak üzere ",DiskDoluluk, "%")
else:
    print ("Disk Doluluk  Normal",DiskDoluluk, "%")





komut_listesi = [
    ("HostName",["hostname"]),
    ("UserName",["whoami"]),
    ("Uptime",["uptime"])
]

Sonuclar=[]

for baslik,komut in komut_listesi:
    sonuc = run_cmd(komut)
    Sonuclar.append((baslik,sonuc))

for baslik,sonuc in Sonuclar:
    print (f"{baslik}:{sonuc}")



