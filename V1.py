import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame

def main():
    try:
        pygame.mixer.init()
    except pygame.error as e:
        print(f"Audio initializing failed: {e}")
        return

    folder = "audio_files"
    if not os.path.isdir(folder):
        print(f"Folder '{folder}' not found.")
        return

    mp3_files = [file for file in os.listdir(folder) if file.endswith(".mp3")]
    if not mp3_files:
        print("No MP3 files found in the folder.")
        return

    while True:
        print("\n****** MP3 Player ******")
        print(" My Song List: ")
        for idx, file in enumerate(mp3_files, start=1):
            print(f" {idx}. {file}")

        choice_input = input("\nEnter the number of the song to play (or 'q' to quit): ")
        if choice_input.lower() == 'q':
            print("Quitting the MP3 player.")
            break

        if not choice_input.isdigit() or int(choice_input) < 1 or int(choice_input) > len(mp3_files):
            print("Invalid choice. Please enter a valid number.")
            continue

        choice = int(choice_input) - 1
        selected_song = mp3_files[choice]
        song_path = os.path.join(folder, selected_song)

        try:
            pygame.mixer.music.load(song_path)
            pygame.mixer.music.play()
            print(f"Playing: {selected_song}")
            print("Commands: 's' to stop, 'r' to restart, 'p' to pause, 'u' to unpause")

            while pygame.mixer.music.get_busy():
                command = input("Enter command: ")
                if command.lower() == 's':
                    pygame.mixer.music.stop()
                    print("Stopped.")
                    break
                elif command.lower() == 'r':
                    pygame.mixer.music.rewind()
                    pygame.mixer.music.play()
                    print("Restarted.")
                elif command.lower() == 'p':
                    pygame.mixer.music.pause()
                    print("Paused.")
                elif command.lower() == 'u':
                    pygame.mixer.music.unpause()
                    print("Unpaused.")

        except pygame.error as e:
            print(f"Error playing {selected_song}: {e}")

if __name__ == "__main__":
    main()