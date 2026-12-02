
import uvicorn

from config import (
    API_HOST,
    API_PORT
)


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

def main():

    print("=" * 55)
    print(" AUTONOMOUS PIPELINE INSPECTION ROBOT")
    print("=" * 55)

    print("[INFO] Starting application...")

    print("[INFO] Raspberry Pi inspection system")
    print("[INFO] API server starting...")

    uvicorn.run(
        "backend.api:app",
        host=API_HOST,
        port=API_PORT,
        reload=False
    )


if __name__ == "__main__":
    main()
