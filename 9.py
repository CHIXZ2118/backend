from flask import Flask, jsonify, request
import requests

app = Flask(__name__)


@app.route("/weather", methods=["GET"])
def weather():
  city = request.args.get("city", "Bangalore").strip()

  if not city:
    return jsonify({"error": "City name cannot be empty"}), 400

  try:
    # 1. Convert city name to latitude & longitude using Open-Meteo Geocoding API
    geo_url = f"https://open-meteo.com{city}&count=1&language=en&format=json"
    geo_res = requests.get(geo_url, timeout=10)
    geo_res.raise_for_status()
    geo_data = geo_res.json()

    if not geo_data.get("results"):
      return jsonify({"error": f"City '{city}' not found"}), 404

    location = geo_data["results"][0]
    latitude = location["latitude"]
    longitude = location["longitude"]
    resolved_city = location["name"]

    # 2. Fetch current weather for those coordinates
    weather_url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        "&current=temperature_2m,wind_speed_10m"
    )
    weather_res = requests.get(weather_url, timeout=10)
    weather_res.raise_for_status()
    weather_data = weather_res.json()

    current = weather_data["current"]
    return (
        jsonify({
            "city": resolved_city,
            "temperature": current["temperature_2m"],
            "wind_speed": current["wind_speed_10m"],
        }),
        200,
    )

  except requests.RequestException as e:
    return jsonify({"error": "Failed to fetch weather data", "details": str(e)}), 502


if __name__ == "__main__":
  app.run(debug=True)
