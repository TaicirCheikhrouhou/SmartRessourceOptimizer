import requests
import random
import time

URL = "http://192.168.49.2:30730/simulate-load"

while True:
    level = random.randint(1,5)  # simulate varying load
    try:
        r = requests.get(URL, params={"level": level})
        print(r.text.strip())
    except Exception as e:
        print("Error:", e)
    time.sleep(1)
