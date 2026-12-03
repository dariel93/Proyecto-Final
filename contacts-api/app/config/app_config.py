import os
from mysql.connector import pooling


dbconfig = {
    "user": "root",
    "password": os.getenv("PASS_DB"), 
    "host": os.getenv("HOST_DB"),
    "port":3306,
    "database": "music_db"
}

connection_pool = pooling.MySQLConnectionPool(
    pool_name="music_pool",
    pool_size=5,
    **dbconfig
)