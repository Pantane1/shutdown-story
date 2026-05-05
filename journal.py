import json
import os
from datetime import datetime, timedelta
from pathlib import Path

class Journal:
    def __init__(self, journal_path="journal.json"):
        self.journal_path = Path(journal_path)
        self.entries = self.load()
    
    def load(self):
        if self.journal_path.exists():
            with open(self.journal_path, 'r') as f:
                return json.load(f)
        return []
    
    def save(self):
        with open(self.journal_path, 'w') as f:
            json.dump(self.entries, f, indent=2)
    
    def add_entry(self, insight):
        entry = {
            "date": datetime.now().isoformat(),
            "insight": insight,
            "tags": self.extract_tags(insight)
        }
        self.entries.append(entry)
        self.save()
        return entry
    
    def extract_tags(self, text):
        # Simple tag extraction (keywords)
        keywords = ["code", "bug", "learned", "discovered", "realized", "fixed", "built"]
        tags = [kw for kw in keywords if kw.lower() in text.lower()]
        return tags if tags else ["general"]
    
    def get_recent_entries(self, days=7):
        cutoff = datetime.now() - timedelta(days=days)
        return [
            e for e in self.entries 
            if datetime.fromisoformat(e["date"]) > cutoff
        ]
    
    def get_threads(self):
        """Find connecting themes across entries"""
        recent = self.get_recent_entries(7)
        if len(recent) < 3:
            return None
        
        # Simple thread detection (can be improved with AI later)
        all_text = " ".join([e["insight"].lower() for e in recent])
        words = all_text.split()
        
        # Find common words (excluding common stopwords)
        stopwords = {"the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with", "by"}
        word_freq = {}
        for word in words:
            if word not in stopwords and len(word) > 3:
                word_freq[word] = word_freq.get(word, 0) + 1
        
        # Get top 3 themes
        themes = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:3]
        return [theme[0] for theme in themes if theme[1] >= 2]