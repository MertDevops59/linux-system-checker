import subprocess

def run_cmd(komut):
    result = subprocess.run(komut, capture_output=True, text=True)
    return result.stdout.strip()
def check_disk():
    disk_root = run_cmd(["df","-h","/"])


    parcalar = disk_root.split()
    disk_doluluk = None
    for parca in parcalar:
        if "%" in parca:
            if parca[:-1].isdigit():
                disk_doluluk = int(parca.strip("%"))



    if disk_doluluk is not None:
        if disk_doluluk >=80:
            return (f"Disk almost full {disk_doluluk}%")
        else:
            return (f"Disk usage normal {disk_doluluk}%")
    else:
        return ("Could not read disk usage")

if __name__ == "__main__":
    print (check_disk())
