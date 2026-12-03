
class AirQualityMonitor:

    @staticmethod
    def calculate_aqi(pm25):

        if pm25 is None:
            return None

        # US EPA PM2.5 AQI breakpoints.
        breakpoints = [
            (0.0, 9.0, 0, 50),
            (9.1, 35.4, 51, 100),
            (35.5, 55.4, 101, 150),
            (55.5, 125.4, 151, 200),
            (125.5, 225.4, 201, 300),
            (225.5, 325.4, 301, 500)
        ]

        # EPA calculation uses PM2.5 truncated to one decimal place.
        concentration = int(float(pm25) * 10) / 10.0

        for low, high, aqi_low, aqi_high in breakpoints:

            if low <= concentration <= high:

                aqi = (
                    (aqi_high - aqi_low)
                    / (high - low)
                ) * (concentration - low) + aqi_low

                return round(aqi)

        if concentration > 325.4:
            return 500

        return 0

    @staticmethod
    def classify(aqi):

        if aqi is None:
            return "Unavailable"

        if aqi <= 50:
            return "Good"

        if aqi <= 100:
            return "Moderate"

        if aqi <= 150:
            return "Unhealthy for Sensitive Groups"

        if aqi <= 200:
            return "Unhealthy"

        if aqi <= 300:
            return "Very Unhealthy"

        return "Hazardous"

    def analyze(self, pm25, co2):

        aqi = self.calculate_aqi(pm25)

        quality = self.classify(aqi)

        return {
            "aqi": aqi,
            "quality": quality,
            "pm25": pm25,
            "co2": co2
        }
