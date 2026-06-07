import requests
import heapq
from datetime import datetime

#PostMan link of my collection https://sonymeda39-3607233.postman.co/workspace/sony-meda39's-Workspace~9ee81e9c-7e19-42fc-8273-c11e2201bc95/collection/55542893-b3f472b8-d423-4c8b-ac8e-0672f13e895e?action=share&source=copy-link&creator=55542893

#Barer token pasted from my credentials using in postman wih below api and json body
# http://4.224.186.213/evaluation-service/auth
#{
#    "email": "smeda6@gitam.in",
#   "name": "sony sree",
#    "rollNo": "2023005238",
#   "accessCode": "wgKtgZ",
#    "clientID": "6694b9ce-a94f-4661-bea8-d144216640d2",
#    "clientSecret": "feyTPYPRgNvMwrng"
#}

ACCESS_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJNYXBDbGFpbXMiOnsiYXVkIjoiaHR0cDovLzIwLjI0NC41Ni4xNDQvZXZhbHVhdGlvbi1zZXJ2aWNlIiwiZW1haWwiOiJzbWVkYTZAZ2l0YW0uaW4iLCJleHAiOjE3ODA4MTMxNTQsImlhdCI6MTc4MDgxMjI1NCwiaXNzIjoiQWZmb3JkIE1lZGljYWwgVGVjaG5vbG9naWVzIFByaXZhdGUgTGltaXRlZCIsImp0aSI6IjRiNzdlNzA0LWM2M2EtNDBlMC05N2RkLTE4ZmFmMTFjN2E1OCIsImxvY2FsZSI6ImVuLUlOIiwibmFtZSI6InNvbnkgc3JlZSIsInN1YiI6IjY2OTRiOWNlLWE5NGYtNDY2MS1iZWE4LWQxNDQyMTY2NDBkMiJ9LCJlbWFpbCI6InNtZWRhNkBnaXRhbS5pbiIsIm5hbWUiOiJzb255IHNyZWUiLCJyb2xsTm8iOiIyMDIzMDA1MjM4IiwiYWNjZXNzQ29kZSI6IndnS3RnWiIsImNsaWVudElEIjoiNjY5NGI5Y2UtYTk0Zi00NjYxLWJlYTgtZDE0NDIxNjY0MGQyIiwiY2xpZW50U2VjcmV0IjoiZmV5VFBZUFJnTnZNd3JuZyJ9.1lNP26TxjCSx_kseecGTJ4u2Rn_wd0s80LhFlXJ_zJw"


url = "http://4.224.186.213/evaluation-service/notifications"

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)

if response.status_code != 200:
    print("Failed to fetch notifications")
    print(response.text)
    exit()

data = response.json()
notifications = data["notifications"]

print("Total Notifications:", len(notifications))


weights = {
    "Placement": 3,
    "Result": 2,
    "Event": 1
}

now = datetime.now()

top_notifications = []

for notification in notifications:

    timestamp = datetime.strptime(
        notification["Timestamp"],
        "%Y-%m-%d %H:%M:%S"
    )

    age_hours = max(
        (now - timestamp).total_seconds() / 3600,
        1
    )

    recency_score = 1000 / age_hours

    priority = (
        weights.get(notification["Type"], 0)
        + recency_score
    )

    if len(top_notifications) < 10:
        heapq.heappush(
            top_notifications,
            (priority, notification)
        )
    else:
        heapq.heappushpop(
            top_notifications,
            (priority, notification)
        )


top_notifications.sort(reverse=True)

print("\nTOP 10 PRIORITY NOTIFICATIONS\n")

for rank, (priority, item) in enumerate(top_notifications, start=1):

    print(f"Rank #{rank}")
    print("ID:", item["ID"])
    print("Type:", item["Type"])
    print("Message:", item["Message"])
    print("Timestamp:", item["Timestamp"])
    print("Priority:", round(priority, 2))
    print("-" * 50)
    
# This is the output expected

'''
 & "C:\Users\Sony Sree\AppData\Local\Python\pythoncore-3.14-64\python.exe" "c:/Users/Sony Sree/Downloads/2023005238_AffordMed/2023005238.py"
Status Code: 200
Total Notifications: 20

TOP 10 PRIORITY NOTIFICATIONS

Rank #1
ID: 2fbb3503-9ae2-4b85-8b11-edde8709fc71
Type: Result
Message: project-review
Timestamp: 2026-06-07 05:34:46
Priority: 168.63
--------------------------------------------------
Rank #2
ID: ad4ad2f7-76c6-4114-ab7e-d342949f9adb
Type: Placement
Message: PayPal Holdings Inc. hiring
Timestamp: 2026-06-07 03:31:16
Priority: 127.08
--------------------------------------------------
Rank #3
ID: 8fe0b416-ba4d-4c32-b9f1-166b7ebc0b57
Type: Result
Message: end-sem
Timestamp: 2026-06-07 03:00:31
Priority: 118.66
--------------------------------------------------
Rank #4
ID: eff1117e-105b-4a22-b36c-acd40a11de1a
Type: Placement
Message: Visa Inc. hiring
Timestamp: 2026-06-07 02:33:31
Priority: 113.84
--------------------------------------------------
Rank #5
ID: 1fdda48a-8d6c-4bdc-a237-e56c956aa031
Type: Placement
Message: Microsoft Corporation hiring
Timestamp: 2026-06-07 02:33:16
Priority: 113.79
--------------------------------------------------
Rank #6
ID: 953dbee4-49a6-414f-86de-cc0d525c127e
Type: Event
Message: cult-fest
Timestamp: 2026-06-07 02:01:31
Priority: 105.65
--------------------------------------------------
Rank #7
ID: 186cd501-a51a-4f60-85c5-9911fa486cd5
Type: Placement
Message: Visa Inc. hiring
Timestamp: 2026-06-06 23:32:31
Priority: 86.07
--------------------------------------------------
Rank #8
ID: cfd3dcbb-2334-4e30-93f9-00a586480c38
Type: Event
Message: induction
Timestamp: 2026-06-06 22:30:01
Priority: 77.45
--------------------------------------------------
Rank #9
ID: e1f02b1c-8335-450b-ac96-96262629807a
Type: Result
Message: internal
Timestamp: 2026-06-06 19:32:16
Priority: 64.33
--------------------------------------------------
Rank #10
ID: 926e0987-466d-47c4-b0ad-87239b8b7971
Type: Result
Message: external
Timestamp: 2026-06-06 19:02:46
Priority: 62.48
--------------------------------------------------
'''
