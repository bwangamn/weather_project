from weather_budy import get_weather
from weather_budy import format_report
city = input("Name a City :")
data = get_weather(city)
print(format_report(data))