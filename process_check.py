import subprocess

def top_processes():
    sonuc = subprocess.run("ps aux --sort=-%mem | head -6",capture_output=True,shell=True,text=True)

    return sonuc.stdout

if __name__ == "__main__":
    print (top_processes())
