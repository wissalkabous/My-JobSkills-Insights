# Compte les compétences distinctes trouvées dans la zone Gold (lit les Parquet dans MinIO)
import pyarrow.parquet as pq
import s3fs

# Connexion à MinIO (depuis l'intérieur du réseau Docker : hôte "minio")
fs = s3fs.S3FileSystem(key="minioadmin", secret="minioadmin",
                       client_kwargs={"endpoint_url": "http://minio:9000"})

# Table Gold : une ligne par (mois, métier, ville, compétence) avec nb_offres
df = pq.read_table("datalake/gold_export/skills_monthly", filesystem=fs).to_pandas()

# Total d'offres par compétence, trié du plus demandé au moins demandé
t = df.groupby("skill")["nb_offres"].sum().sort_values(ascending=False)

print("Compétences distinctes trouvées :", len(t))
print("\nTop 15 :\n", t.head(15))
print("\n5 moins fréquentes :\n", t.tail(5))