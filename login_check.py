def check_logins():
    try:
        with open("/var/log/auth.log") as f:
            lines = f.readlines()
    except PermissionError:
        print("auth.log okunamadı sudo ile çalıştır")
        return
    except FileNotFoundError:
        print("auth.log Bulunamadı")
        return

    sayac = {}
    for line in lines:
        if "Failed password" in line and "sshd-session" in line:
            kelimeler = line.split()
            ip = kelimeler[kelimeler.index("from") + 1]
            if ip in sayac:
                sayac[ip] = sayac[ip] + 1
            else:
                sayac[ip] = 1

    if sayac:
        for ip in sayac:
            print(ip, "→", sayac[ip], "hatalı deneme")
    else:
        print("Hatalı giriş yok")
if __name__=="__main__":
    check_logins()

