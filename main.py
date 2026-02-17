# 1. 必要なツールのインストール
!pip install selenium
!apt-get update
!apt-get install -y chromium-browser chromium-chromedriver

import requests
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# --- 設定項目 ---
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1473222356943110279/kr6h4rtrzp57PX6y3DKwtPPFPU-FDUINkHCH8JJXZG_PyzrZorM-odignk0j5cfJ5HJb"
ENTRANCE_URL = "https://ticket.pia.jp/sp/lp/event.do?lpPath=sixtones26ip-aco"
TARGET_ACTION = "eventCd=2548300" # 千葉公演
INTERVAL = 30 # 5分おきにチェック（お好みで調整）

def send_discord(msg):
    data = {"content": msg}
    requests.post(DISCORD_WEBHOOK_URL, json=data)

# ブラウザの設定
options = Options()
options.add_argument('--headless')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')

def check_pia():
    driver = webdriver.Chrome(options=options)
    try:
        driver.get(ENTRANCE_URL)
        time.sleep(3)
        
        # 千葉公演のフォームを探す
        forms = driver.find_elements(By.TAG_NAME, "form")
        for form in forms:
            action = form.get_attribute("action")
            if TARGET_ACTION in action:
                button = form.find_element(By.TAG_NAME, "button")
                is_disabled = button.get_attribute("disabled")
                
                # disabled属性がなくなったら（Noneになったら）活性化
                if is_disabled is None:
                    send_discord("【SixTONES復活か!?】\n千葉公演のボタンが押せるようになってるよ！急いで！")
                    return True
                else:
                    print(f"{time.strftime('%H:%M:%S')} まだ予定枚数終了です。")
        return False
    except Exception as e:
        print(f"エラー発生: {e}")
        return False
    finally:
        driver.quit()

# 監視ループ
send_discord("監視を開始したよ。何かあればここに送るね。")
while True:
    if check_pia():
        break
    time.sleep(INTERVAL)
