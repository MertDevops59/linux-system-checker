import os

from telegram_alert import send_message

KNOWN_IPS = ["192.168.56.102"]
LOG_FILE = os.path.expanduser("~/login_alerts.log")

def alert_login(ip):
    if ip in  KNOWN_IPS:
        send_message("🟢 Mert, hoş geldin sunucuya")
    else:
        send_message("🔴 KIRMIZI ALARM! Tanımlı olmayan biri girdi: " + ip)

def check_new_logins():
    with open(LOG_FILE) as f:
        seen = f.read()
    with open("/var/log/auth.log") as f:
        for line in f:
            if "Accepted password" in line and "sshd-session" in line:
                if line not in seen:
                    words = line.split()
                    ip = words[words.index("from") + 1]
                    alert_login(ip)
                    with open(LOG_FILE, "a") as log:
                        log.write(line)

if __name__ == "__main__":
    check_new_logins()


