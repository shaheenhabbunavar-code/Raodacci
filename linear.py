import pymysql 
from sqlalchemy import create_engine
import pandas as pd

username = "root"
password = "system"
host = "localhost"

port = 3306
database = "roadsafedb"

# 1. CSV padho (apni file ka naam/path daalo)
df = pd.read_csv("combined_road_safety.csv")


# 2. MySQL connection
engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}")

# 3. Table banao aur data daalo
table_name="safedata"
df.to_sql(table_name, engine, if_exists="replace", index=False)

print("Done! Rows inserted:", len(df),engine)