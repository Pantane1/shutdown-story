import time
import subprocess
from datetime import datetime, time as dt_time
from journal import Journal

def should_run_now():
    """Check if it's 10 PM and we haven't run today"""
    now = datetime.now()
    journal = Journal()
    
    # Check if already wrote today
    today_entries = [e for e in journal.entries 
                     if datetime.fromisoformat(e["date"]).date() == now.date()]
    
    return now.hour == 22 and not today_entries

def run_reminder():
    """Launch the main app"""
    subprocess.run(["python", "story.py"])

def scheduler_loop():
    print("🕒 Shutdown Story Scheduler Running...")
    print("⏰ Will remind you every night at 10 PM")
    print("Press Ctrl+C to stop\n")
    
    while True:
        if should_run_now():
            print(f"\n🔔 It's {datetime.now().strftime('%I:%M %p')} - Time for your daily insight!")
            run_reminder()
        
        time.sleep(60)  # Check every minute

if __name__ == "__main__":
    try:
        scheduler_loop()
    except KeyboardInterrupt:
        print("\n\n👋 Scheduler stopped. Run 'python story.py' manually anytime.")