WAKE_WORD = "jarvis"
CITY = "Indore"
LANGUAGE = "en-IN"

WEBSITES = {
    "google": "https://google.com",
    "youtube": "https://youtube.com",
    "linkedin": "https://linkedin.com",
    "github": "https://github.com",
}

WEATHER_KEYWORDS = ["weather", "vedar", "mausam"]

# Ye shabd aaye to samjho user Hindi mein bol raha hai
HINDI_WORDS = ["kholo", "batao", "bajao", "chalao", "karo", "kya", "hai",
               "mausam", "gaana", "gana", "mujhe", "zara"]

# Jarvis ke jawab dono bhashaon mein
RESPONSES = {
    "opening":        {"en": "Opening {}",                "hi": "{} khol raha hoon"},
    "playing":        {"en": "Playing {}",                "hi": "{} baja raha hoon"},
    "searching":      {"en": "Searching {} on YouTube",   "hi": "YouTube par {} dhoondh raha hoon"},
    "which_song":     {"en": "Which song should I play?", "hi": "Kaunsa gaana bajaun?"},
    "not_understood": {"en": "Sorry, I did not understand the command",
                       "hi": "Maaf kijiye, mujhe samajh nahi aaya"},
}