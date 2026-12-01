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
               "mausam", "gaana", "gana", "badhao", "ghatao", "kam", 
               "lo", "meri", "mein", "daalo", "dalo", "hatao", "dikhao",
                 "sunao", "saaf" "kitni", "kitne", "baje", "samay" "mujhe", "zara"]

# Jarvis ke jawab dono bhashaon mein
RESPONSES = {
    "opening":        {"en": "Opening {}",                "hi": "{} khol raha hoon"},
    "playing":        {"en": "Playing {}",                "hi": "{} baja raha hoon"},
    "searching":      {"en": "Searching {} on YouTube",   "hi": "YouTube par {} dhoondh raha hoon"},
    "which_song":     {"en": "Which song should I play?", "hi": "Kaunsa gaana bajaun?"},
    "ai_busy":        {"en": "My AI brain is busy right now, please try again in a minute",
                        "hi": "Abhi mera AI dimaag busy hai, ek minute baad try kijiye"},
    "reminder_set":    {"en": "Okay, I will remind you in {}",
                         "hi": "Theek hai, {} baad yaad dila dunga"},
    "reminder_alert":  {"en": "Reminder: {}",
                         "hi": "Yaad dila raha hoon: {}"},
    "reminder_unclear": {"en": "After how much time should I remind you?",
                         "hi": "Kitni der baad yaad dilaun?"},
        "app_failed":  {"en": "Sorry, I could not open {}", "hi": "Maaf kijiye, {} nahi khul paya"},
    "volume_up":   {"en": "Volume increased",            "hi": "Awaaz badha di"},
    "volume_down": {"en": "Volume decreased",            "hi": "Awaaz kam kar di"},
    "volume_mute": {"en": "Muted",                       "hi": "Awaaz band kar di"},
    "screenshot":  {"en": "Screenshot saved",            "hi": "Screenshot le liya"},
    "battery":     {"en": "Battery is at {} percent{}",  "hi": "Battery {} percent hai{}"},
    "charging":    {"en": ", and charging",              "hi": ", aur charge ho rahi hai"},
    "no_battery":  {"en": "I could not find a battery on this computer",
                    "hi": "Is computer mein battery nahi mili"},
    "time":        {"en": "It is {}",                    "hi": "Abhi {} baj rahe hain"},
    "locking":     {"en": "Locking your computer",       "hi": "Computer lock kar raha hoon"},
        "reminder_missed": {"en": "While I was off, you missed a reminder: {}",
                        "hi": "Jab main band tha, tab ka reminder: {}"},
    "todo_added":      {"en": "Added {} to your list",       "hi": "{} aapki list mein daal diya"},
    "todo_removed":    {"en": "Removed {} from your list",   "hi": "{} list se hata diya"},
    "todo_not_found":  {"en": "I could not find {} in your list", "hi": "List mein {} nahi mila"},
    "todo_empty":      {"en": "Your list is empty",          "hi": "Aapki list khaali hai"},
    "todo_list":       {"en": "You have {} items: {}",       "hi": "Aapki list mein {} cheezein hain: {}"},
    "todo_cleared":    {"en": "Your list is cleared",        "hi": "List saaf kar di"},
        "goodbye": {"en": "Okay, call me when you need me", "hi": "Theek hai, zaroorat ho to bulana"},
    "todo_unclear":    {"en": "What should I add or remove?", "hi": "Kya add ya remove karun?"},                                         
    "not_understood": {"en": "Sorry, I did not understand the command",
                       "hi": "Maaf kijiye, mujhe samajh nahi aaya"},
}
# Step 3 wali list se model ka naam yahan daalo
# Pehla model main hai, baaki backup (agar pehla busy ho)
GEMINI_MODELS = ["gemini-3.8-flash", "gemini-3.5-flash-lite"]

AI_INSTRUCTIONS = """You are Jarvis, a friendly voice assistant.
Rules:
- Reply in 1 to 2 short sentences, because your reply will be spoken aloud.
- If the user speaks Hinglish, reply in Hinglish using Roman script (not Devanagari).
- Never use markdown, bullet points, emojis or special symbols."""
# Natural voices (edge-tts)
VOICE_HINDI = "hi-IN-SwaraNeural"     # female; male chahiye to "hi-IN-MadhurNeural"
VOICE_ENGLISH = "en-IN-NeerjaNeural"  # Indian English; male: "en-IN-PrabhatNeural"
# Bolne wala naam : Windows command
APPS = {
    "notepad": "notepad",
    "calculator": "calc",
    "paint": "mspaint",
    "command prompt": "cmd",
    "file explorer": "explorer",
    "vs code": "code",
}
FOLLOW_UP_SECONDS = 8   # command ke baad kitni der aur sune
STOP_WORDS = ["bas", "stop", "thanks", "thank", "shukriya", "bye"]