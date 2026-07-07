# 🏏 Cricket OCR Summarization Pipeline

## Overview

This project is the **Phase 1** implementation of a cricket video processing pipeline developed during my internship. The pipeline automatically extracts scoreboard information from cricket match videos using computer vision and Optical Character Recognition (OCR).

The system processes cricket videos, detects the scoreboard, extracts the scoreboard region, filters low-quality frames, performs OCR on the extracted scoreboard, and generates structured JSON outputs representing scoreboard changes throughout the match.

---

## Features

- 🎥 Process multiple cricket videos automatically
- 🖼️ Extract frames from videos
- 🎯 Detect scoreboards using template matching
- 🔍 Filter blurred scoreboard images
- ✂️ Crop scoreboard regions automatically
- 📝 Extract scoreboard text using EasyOCR
- 📄 Generate timeline-wise JSON outputs
- ⏩ Skip already processed videos to resume processing efficiently

---

## Pipeline

```
Cricket Video
      │
      ▼
Frame Extraction
      │
      ▼
Scoreboard Detection
(Template Matching)
      │
      ▼
Region Extraction
      │
      ▼
Blur Detection
      │
      ▼
EasyOCR
      │
      ▼
Scoreboard Change Detection
      │
      ▼
Timeline JSON Output
```

---

## Project Structure

```
CRICKET_OCR_SUMMARIZATION/
│
├── main.py                  # Main pipeline
├── frame_sampler.py         # Video frame extraction
├── Template_matcher.py      # Scoreboard detection
├── region_extractor.py      # Scoreboard cropping
├── blur_checker.py          # Blur detection
├── ocr_reader.py            # EasyOCR-based text extraction
├── template.png             # Scoreboard template image
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Requirements

- Python 3.10+
- OpenCV
- EasyOCR
- NumPy
- Pillow

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Usage

1. Clone the repository:

```bash
git clone https://github.com/<your-username>/CRICKET_OCR_SUMMARIZATION.git
```

2. Navigate to the project folder:

```bash
cd CRICKET_OCR_SUMMARIZATION
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Update the dataset path in `main.py` with the location of your cricket videos.

5. Run the pipeline:

```bash
python main.py
```

---

## Output

The pipeline generates:

- Extracted scoreboard regions
- OCR results
- Timeline-wise JSON files containing scoreboard updates for each processed video

Example JSON structure:

```json
{
  "video": "match_01.mp4",
  "timeline": [
    {
      "frame_id": "frame_120.jpg",
      "ocr_result": {
        "score": "145/3",
        "overs": "18.2"
      }
    }
  ]
}
```

---

## Technologies Used

- Python
- OpenCV
- EasyOCR
- NumPy
- Image Processing
- Template Matching

---

## Future Work

Phase 2 of this project focuses on multimodal cricket video summarization and automated commentary generation using vision-language models.

---

## Author

**Debarati Sah**

B.Tech, Electrical Engineering  
National Institute of Technology Durgapur