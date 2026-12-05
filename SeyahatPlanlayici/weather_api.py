import requests

class WeatherAPI:
    def get_weather(self, latitude, longitude):
        url = 'https://api.open-meteo.com/v1/forecast'
        params = {'latitude':latitude, 'longitude':longitude,
                  'current':'temperature_2m,relative_humidity_2m,wind_speed_10m',
                  'timezone':'Europe/Istanbul'}
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        current = response.json()['current']
        return {'temperature':current['temperature_2m'],
                'humidity':current['relative_humidity_2m'],
                'wind_speed':current['wind_speed_10m'],
                'weather_time':current['time']}
