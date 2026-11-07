import subprocess

def run_cmd(komut):
    result = subprocess.run(komut, capture_output=True, text=True)
    return result.stdout.strip()

disk_root = run_cmd(["df","-h","/"])


Parçalar = disk_root.split()
DiskDoluluk = None
for Parca in Parçalar:
    if "%" in Parca:
        if Parca[:-1].isdigit():
            DiskDoluluk = int(Parca.strip("%"))



if DiskDoluluk is not None:
    if DiskDoluluk >=80:
        print ("Disk Disk Dolmak üzere ",DiskDoluluk, "%")
    else:
        print ("Disk Doluluk  Normal",DiskDoluluk, "%")
else:
    print ("Disk doululk değeri okumadı")
