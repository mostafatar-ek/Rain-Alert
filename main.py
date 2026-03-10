import smtplib
import requests
api_key = "YOUR API"
account_sid = "YOUR SID"
auth_token = "YOUR AUTH TOKEN"
my_email ="YOUR EMAIL"
password = "YOUR PASS"
LAT = 41.299496
LONG = 69.240074
weather_params = {
    "lat": LAT,
    "lon": LONG,
    "appid": api_key,
    "cnt":4
}
response = requests.get("https://api.openweathermap.org/data/2.5/forecast",params=weather_params)
response.raise_for_status()
weather_data = response.json()

will_rain = False
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code) < 700:
        will_rain = True
if will_rain:
    connection = smtplib.SMTP("smtp.gmail.com", 587)
    connection.starttls()
    connection.login(user=my_email, password=password)
    connection.sendmail(from_addr=my_email, to_addrs="proytxox@gmail.com",
                            msg="Bring an umberlla")
    connection.quit()
    connection.close()
