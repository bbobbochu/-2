import requests
import schedule
import time

# 1. 디스코드 웹후크 URL
WEBHOOK_URL = "https://discord.com/api/webhooks/1409472513720713287/wTf5LRwV3gMaSX3YYc1KMdfoktfWT-aMSYE8mvDID83FIxn1SfBh8lsop7bWoGrkHnV-"

# 2. 알람 메시지 보내는 함수
def send_alarm(message):
    data = {"content": f"@here {message}"}
    response = requests.post(WEBHOOK_URL, json=data)
    if response.status_code == 204:
        print(f"알람 전송 성공: {message}")
    else:
        print(f"전송 실패: {response.status_code}, {response.text}")

# 3. 55분 단위 알람 시간
alarm_55 = [
    "12:55", "14:55", "16:55", "18:55", "20:55", "22:55",
    "00:55", "02:55", "08:55", "10:55"
]

# 4. 59분 단위 알람 시간
alarm_59 = [
    "12:59", "14:59", "16:59", "18:59", "20:59", "22:59",
    "00:59", "02:59", "08:59", "10:59"
]

# 5. 스케줄 등록
for t in alarm_55:
    schedule.every().day.at(t).do(send_alarm, "퀴즈 랜마 5분전 🐰✨")

for t in alarm_59:
    schedule.every().day.at(t).do(send_alarm, "퀴즈 랜마 1분전 🐰⏰")

print("귀여운 알람 봇 시작! 🐰")

# 6. 무한 루프
while True:
    schedule.run_pending()
    time.sleep(30)

