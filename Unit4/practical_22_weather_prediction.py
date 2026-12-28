"""Practical 22: Probabilistic weather prediction from humidity and temperature."""

def predict_weather(humidity, temperature):
    # Simple illustrative likelihood model; scores are normalized to sum to 1.
    scores = {
        "Rainy": 0.15 + (humidity / 100) * 0.70 + (0.10 if temperature < 25 else 0),
        "Cloudy": 0.35 + (humidity / 100) * 0.25,
        "Sunny": 0.65 - (humidity / 100) * 0.55 + (0.15 if temperature >= 30 else 0),
    }
    total = sum(scores.values())
    return {weather: score / total for weather, score in scores.items()}


def main():
    print("WEATHER PREDICTION")
    humidity = float(input("Humidity (0-100%): "))
    temperature = float(input("Temperature in Celsius: "))
    if not 0 <= humidity <= 100:
        print("Humidity must be between 0 and 100.")
        return
    probabilities = predict_weather(humidity, temperature)
    print("\nEstimated weather probabilities:")
    for weather, probability in sorted(probabilities.items(), key=lambda item: item[1], reverse=True):
        print(f"{weather}: {probability:.2%}")
    print("\nPrediction:", max(probabilities, key=probabilities.get))


if __name__ == "__main__":
    main()
