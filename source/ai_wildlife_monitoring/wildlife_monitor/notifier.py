
import requests
from . import config


class TelegramNotifier:

    def __init__(self):

        self.enabled = (
            config.TELEGRAM_ENABLED
            and bool(config.TELEGRAM_BOT_TOKEN)
            and bool(config.TELEGRAM_CHAT_ID)
        )

    def send_detection(
        self,
        image_path,
        species,
        confidence,
        location
    ):

        if not self.enabled:
            return

        caption = (
            f"Wildlife detected: {species}\n"
            f"Confidence: {confidence:.1%}"
        )

        if location:

            lat = location["latitude"]
            lon = location["longitude"]

            caption += (
                f"\nGPS: {lat:.6f}, {lon:.6f}"
                f"\nMap: https://maps.google.com/?q={lat},{lon}"
            )

        url = (
            "https://api.telegram.org/bot"
            f"{config.TELEGRAM_BOT_TOKEN}/sendPhoto"
        )

        try:

            with open(image_path, "rb") as photo:

                response = requests.post(
                    url,
                    data={
                        "chat_id": config.TELEGRAM_CHAT_ID,
                        "caption": caption
                    },
                    files={"photo": photo},
                    timeout=30
                )

            response.raise_for_status()

            if not response.json().get("ok"):

                print(
                    f"[TELEGRAM] API error: {response.text}"
                )

            else:

                print("[TELEGRAM] Alert sent.")

        except Exception as exc:

            print(
                f"[TELEGRAM] Could not send alert: {exc}"
            )
