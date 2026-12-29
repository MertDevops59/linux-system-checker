from telegram_alert import send_message

KNOWN_IPS = ["192.168.56.102"]

def alert_login(ip):
    if ip in  KNOWN_IPS:
        send_message("🟢 Mert, hoş geldin sunucuya")
    else:
        send_message("🔴 KIRMIZI ALARM! Tanımlı olmayan biri girdi: " + ip)

if __name__ == "__main__":
    alert_login("192.168.56.102")
    alert_login("192.168.56.1")
