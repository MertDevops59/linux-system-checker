from telegram_alert import send_message

KNOWN_IPS = ["192.168.56.102"]

def alert_login(ip):
    if ip in  KNOWN_IPS:
        send_message("🟢 Mert, hoş geldin sunucuya")
    else:
        send_message("🔴 KIRMIZI ALARM! Tanımlı olmayan biri girdi: " + ip)

def last_login():
    ip = None
    with open("/var/log/auth.log") as f:
        for line in f:
            if "Accepted password" in line and "sshd-session" in line:
                words = line.split()
                ip = words[words.index("from") + 1]
    return ip

if __name__ == "__main__":
    ip = last_login()
    if ip:
        alert_login(ip)
