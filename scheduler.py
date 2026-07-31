import time
import schedule
from main import organize
from settings_manager import load_settings


def job():
    settings = load_settings()
    if not settings.get("enabled", True):
        return
    print(f"[{time.strftime('%H:%M:%S')}] Organizing...")
    organize(folder=settings.get("folder"), verbose=True)


def setup_schedule():
    schedule.clear()
    settings = load_settings()
    minutes = settings.get("interval_minutes", 60)
    schedule.every(minutes).minutes.do(job)


def run():
    print("📁 Smart Organizer running in background...")
    print("   Press Ctrl+C to stop\n")
    setup_schedule()
    job()  # run once immediately

    last_minutes = load_settings().get("interval_minutes", 60)

    while True:
        # Reload schedule if settings changed
        current_minutes = load_settings().get("interval_minutes", 60)
        if current_minutes != last_minutes:
            setup_schedule()
            last_minutes = current_minutes
            print(f"⏰ Rescheduled to every {current_minutes} min")

        schedule.run_pending()
        time.sleep(30)  # check every 30 sec


if __name__ == "__main__":
    run()