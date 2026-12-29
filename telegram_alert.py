import os
import urllib.parse
import urllib.request

def load_settings():
    settings = {}
    with open(os.path.expanduser("~/.telegram_env")) as f:
        for line in  f :
            key,value = line.strip().split("=",1)
            settings[key]  = value 
    return settings
def send_message(text):
    settings = load_settings()
    url = "https://api.telegram.org/bot" + settings["TELEGRAM_TOKEN"] + "/sendMessage"
    data = urllib.parse.urlencode({
        "chat_id": settings["TELEGRAM_CHAT_ID"],
        "text": text
    }).encode()
    urllib.request.urlopen(url, data=data, timeout=10)

if __name__ == "__main__":
    send_message("Merhaba Mert, ben Sunucu Bekçisi")
