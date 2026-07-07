import os
import json
import shutil
from ocr_reader import read_scoreboard
from frame_sampler import extract_frames
from region_extractor import extract_scoreboard
from blur_checker import is_blurry
from Template_matcher import has_scoreboard


video_folder = input("Enter the path to the folder containing cricket videos: ").strip()

os.makedirs("timeline_json_outputs", exist_ok=True)

# Collect all valid videos
video_files = []

for f in sorted(os.listdir(video_folder)):

    if not f.endswith(".mp4"):
        continue

    full_path = os.path.join(video_folder, f)

    if os.path.getsize(full_path) == 0:
        print(f"Skipping empty file: {f}")
        continue

    video_files.append(f)

print(f"\nFound {len(video_files)} valid videos.")

# Process videos
for video_file in video_files:

    json_name = os.path.splitext(video_file)[0] + ".json"
    json_path = os.path.join("timeline_json_outputs", json_name)

    # Skip videos already processed
    if os.path.exists(json_path):
        print(f"Skipping already processed video: {video_file}")
        continue

    print("\n" + "=" * 60)
    print(f"Processing Video: {video_file}")
    print("=" * 60)

    video_path = os.path.join(video_folder, video_file)

    # Clear frames folder
    if os.path.exists("frames"):
        shutil.rmtree("frames")
    os.makedirs("frames", exist_ok=True)

    # Clear outputs folder
    if os.path.exists("outputs"):
        shutil.rmtree("outputs")
    os.makedirs("outputs", exist_ok=True)

    frame_paths = extract_frames(video_path)

    if frame_paths is None:
        print(f"Skipping {video_file} (could not open video)")
        continue

    if len(frame_paths) == 0:
        print(f"Skipping {video_file} (no frames extracted)")
        continue

    timeline = []
    previous_state = None

    for frame in frame_paths:

        try:

            if not has_scoreboard(frame):
                continue

            scoreboard_path = extract_scoreboard(frame)

            if is_blurry(scoreboard_path):
                continue

            score_data = read_scoreboard(scoreboard_path)

            if not score_data:
                continue

            score = score_data.get("score")
            overs = score_data.get("overs")

            # Skip incomplete OCR results
            if score is None or overs is None:
                continue

            current_state = (score, overs)

            # Save only when scoreboard changes
            if current_state == previous_state:
                continue

            previous_state = current_state

            frame_record = {
                "frame_id": os.path.basename(frame),
                "ocr_result": score_data
            }

            timeline.append(frame_record)

            print("\nScoreboard Change Detected:")
            print(frame_record)

        except Exception as e:
            print(f"Error processing frame {frame}: {e}")
            continue

    result = {
        "video": video_file,
        "timeline": timeline
    }

    with open(json_path, "w") as f:
        json.dump(result, f, indent=4)

    print(f"\nSaved Timeline JSON -> {json_path}")

print("\nFinished processing all remaining videos.")