import os

LINE = "Jiujiu, a small furry landlord who tracks cat litter through the hall, supervises every late-night edit, and treats an empty bowl as a breach of contract."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE + "\n")
