from arango import ArangoClient
from config.envconfig import *

client = ArangoClient(hosts=f'http://{ARANGO_HOST}:{ARANGO_PORT}')
db = client.db(
    ARANGO_DB,
    username=ARANGO_USER,   
    password=ARANGO_PASSWORD
)

try:
    cursor = db.aql.execute('RETURN "Connected successfully to prp_finance!"')
    for result in cursor:
        print(result)
except Exception as e:
    print("❌ Connection failed:", e)
