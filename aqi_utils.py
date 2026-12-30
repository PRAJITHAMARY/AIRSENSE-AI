
def classify_aqi(aqi):

    if aqi <= 50:
        return {
            "category": "Good",
            "description": "Minimal impact on health.",
            "color": "#5C9C98"
        }

    elif aqi <= 100:
        return {
            "category": "Satisfactory",
            "description": "Minor breathing discomfort to sensitive people.",
            "color": "#9BAF91"
        }

    elif aqi <= 200:
        return {
            "category": "Moderate",
            "description": "Breathing discomfort to people with lung, asthma or heart conditions.",
            "color": "#C9A96E"
        }

    elif aqi <= 300:
        return {
            "category": "Poor",
            "description": "Breathing discomfort to most people on prolonged exposure.",
            "color": "#C78375"
        }

    elif aqi <= 400:
        return {
            "category": "Very Poor",
            "description": "Respiratory illness risk on prolonged exposure.",
            "color": "#9B86BD"
        }

    else:
        return {
            "category": "Severe",
            "description": "Health effects may occur even in healthy people.",
            "color": "#8064A8"
        }


print("AQI CATEGORY CLASSIFIER CREATED SUCCESSFULLY!")
