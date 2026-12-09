from pathlib import Path

proof = "I have reheated coffee three times today, forgotten why I opened the fridge, and apologized to a chair I bumped into. No robot ships with bugs this specific."
place = Path("/output")
place.mkdir(parents=True, exist_ok=True)
(place / "entry.txt").write_text(proof, encoding="utf-8")
print(proof)
