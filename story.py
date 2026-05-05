import os
import sys
from datetime import datetime
from journal import Journal

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    print("=" * 60)
    print("📖 SHUTDOWN STORY".center(60))
    print("=" * 60)
    print()

def ask_question():
    clear_screen()
    print_header()
    
    print("✨ The day is ending...")
    print()
    print("🎯 What's the ONE thing you learned today?")
    print()
    print("(It can be big or small - a code fix, a life lesson, a new word, anything!)")
    print()
    print("-" * 60)
    print()
    
    insight = input("➜ ").strip()
    
    if not insight:
        print("\n❌ Nothing learned? Even 'I learned to rest' counts! Try again.")
        input("\nPress Enter to continue...")
        return ask_question()
    
    return insight

def show_recent_insights(journal):
    recent = journal.get_recent_entries(7)
    if not recent:
        return
    
    print("\n" + "=" * 60)
    print("📚 RECENT INSIGHTS (last 7 days)".center(60))
    print("=" * 60)
    print()
    
    for entry in reversed(recent[-5:]):  # Show last 5
        date = datetime.fromisoformat(entry["date"]).strftime("%b %d")
        print(f"📅 {date}: {entry['insight'][:80]}")
    
    print()

def show_threads(journal):
    threads = journal.get_threads()
    if threads:
        print("\n" + "=" * 60)
        print("🔗 EMERGING THEMES".center(60))
        print("=" * 60)
        print()
        print(f"✨ You've been focusing on: {', '.join(threads)}")
        print()
        print("Keep building on these threads! 🌱")

def main():
    journal = Journal()
    
    print_header()
    print("Welcome to Shutdown Story 🌙")
    print()
    print("This app will help you capture daily learnings")
    print("and discover patterns in your growth.")
    print()
    
    input("Press Enter to begin your first entry...")
    
    while True:
        insight = ask_question()
        
        # Save the entry
        entry = journal.add_entry(insight)
        print(f"\n✅ Saved! Thanks for sharing your learning from {datetime.now().strftime('%B %d')}.")
        
        # Show recent insights
        show_recent_insights(journal)
        
        # Show emerging threads
        show_threads(journal)
        
        print()
        print("-" * 60)
        print()
        
        again = input("Add another insight from today? (y/n): ").lower()
        if again != 'y':
            break
    
    print("\n" + "=" * 60)
    print("🌙 Goodnight! Your story is being written, one day at a time.")
    print("=" * 60)
    print("\n(You can run this app again tomorrow to add more!)")

if __name__ == "__main__":
    main()