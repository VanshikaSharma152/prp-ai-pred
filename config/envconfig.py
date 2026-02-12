from dotenv import load_dotenv
import os

load_dotenv()

# Fetching database connection details from environment variables
ARANGO_HOST = os.getenv('ARANGO_HOST')
ARANGO_PORT = os.getenv('ARANGO_PORT')
ARANGO_USER = os.getenv('ARANGO_USER')
ARANGO_PASSWORD = os.getenv('ARANGO_PASSWORD')
ARANGO_DB = os.getenv('ARANGO_DB')