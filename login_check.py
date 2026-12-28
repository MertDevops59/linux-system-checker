
def check_logins():

    try:
        with open("/var/log/auth.log") as f:
            lines = f . readlines ()
    except PermissionError:
        print ("auth.log okunamadı sudo ile çalıştır")
        return
    except FileNotFoundError:
        print ("auth.log Bulunamadı")
        return
    for  line in lines:
        if  "Failed password" in line and "sshd-session" in line:
            print (line)
            kelimeler = line.split()
            print(kelimeler)
check_logins()


