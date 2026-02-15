# 🎵 Mood-Based Music Recommendation Mini Project
# By Bhoomi Srivastava

import random

def get_user_mood():
    print("Welcome to MoodTunes! 🎶")
    print("How are you feeling today?")
    print("1. Happy 😄")
    print("2. Sad 😢")
    print("3. Energetic ⚡")
    print("4. Relaxed 😌")
    
    while True:
        try:
            mood_choice = int(input("Enter your mood number (1-4): "))
            if mood_choice in [1,2,3,4]:
                return mood_choice
            else:
                print("Please enter a number between 1 and 4.")
        except ValueError:
            print("Invalid input! Enter a number.")

def recommend_song(mood):
    songs = {
        1: ["Happy - Pharrell Williams", "Walking on Sunshine - Katrina & The Waves", "Can't Stop the Feeling - Justin Timberlake"],
        2: ["Someone Like You - Adele", "Fix You - Coldplay", "Stay With Me - Sam Smith"],
        3: ["Eye of the Tiger - Survivor", "Stronger - Kanye West", "Lose Yourself - Eminem"],
        4: ["Weightless - Marconi Union", "Clair de Lune - Debussy", "Sunset Lover - Petit Biscuit"]
    }
    return random.choice(songs[mood])

def main():
    mood = get_user_mood()
    song = recommend_song(mood)
    print("\nBased on your mood, we recommend listening to:")
    print(f"🎧 {song}")

if __name__ == "__main__":
    main()
