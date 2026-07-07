import easyocr
import re

def parse_scoreboard(texts):
    data = {}

    for text in texts:

        if "SA" in text:
            data["team1"] = "SA"

        if "IND" in text:
            data["team2"] = "IND"

        if re.match(r"^\d+-\d+$", text):
            data["score"] = text

        m = re.search(r"\d+\.\d+", text)
        if m:
            data["overs"] = m.group()

    return data


def read_scoreboard(image_path):
    reader = easyocr.Reader(['en'])

    texts = reader.readtext(image_path, detail=0)

    print("\nRaw OCR Output:")
    print(texts)

    data = parse_scoreboard(texts)

    return data