import os
import shutil
import math

# SOURCE: where your current songs are
source_folder = r"C:\Users\ranji\Music\[SPOTDOWNLOADER.COM] ఘంటసాల మధుర గీతాలు (1)"
# DESTINATION: where car-ready songs will be stored
destination_folder = r"C:\Users\ranji\Music\Ghantasala songs"

# Create destination if it doesn’t exist
os.makedirs(destination_folder, exist_ok=True)

# Get MP3 files only
songs = [f for f in os.listdir(source_folder) if f.lower().endswith(".mp3")]
songs.sort()

# Split into chunks of max 99 songs
max_per_folder = 99
total_folders = math.ceil(len(songs) / max_per_folder)

song_count = 0
for folder_num in range(1, total_folders + 1):
    folder_path = os.path.join(destination_folder, str(folder_num))
    os.makedirs(folder_path, exist_ok=True)
    
    for song in songs[(folder_num-1)*max_per_folder : folder_num*max_per_folder]:
        song_count += 1
        new_name = f"song{song_count:04}.mp3"  # song0001.mp3 format
        src_path = os.path.join(source_folder, song)
        dst_path = os.path.join(folder_path, new_name)
        shutil.move(src_path, dst_path)  # move instead of copy

print(f"✅ {song_count} songs moved, renamed, and split into {total_folders} folders at {destination_folder}")
