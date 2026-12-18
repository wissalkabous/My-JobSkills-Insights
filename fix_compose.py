from pathlib import Path

path = Path("docker-compose.yml")
text = path.read_text(encoding="utf-8")

old = '''    # 4000 offres rejouées d'un coup (backfill), puis flux continu de 3 msg/s
    command: ["python", "producer.py", "--mode", "generate", "--backfill", "4000", "--rate", "3"]
    restart: unless-stopped
'''
new = '''    # Rejeu du CSV Kaggle (fusionné par scripts/prepare_kaggle_dataset.py) à 100 messages/seconde
    command: ["python", "producer.py", "--mode", "csv", "--csv-path", "/app/data/jobs_merged.csv", "--rate", "100"]
    volumes:
      - ./data:/app/data:ro
    restart: on-failure
'''
crlf = "\r\n" in text
text_lf = text.replace("\r\n", "\n")
if text_lf.count(old) != 1:
    raise SystemExit("Bloc producer non trouve tel quel. Rien n'a ete change.")
text_lf = text_lf.replace(old, new)
path.write_text(text_lf.replace("\n", "\r\n") if crlf else text_lf, encoding="utf-8", newline="")
print("docker-compose.yml modifie : le producteur rejoue maintenant data/jobs_merged.csv")
