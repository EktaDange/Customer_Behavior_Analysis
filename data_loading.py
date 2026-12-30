import pandas as pd
from sqlalchemy import create_engine
import os

from sqlalchemy import create_engine
from data_cleaning_preprocessing import df

username = 'postgres'
password = '2000'
host = 'localhost'
port = '5432'
database = 'customer_behavior'

engine=create_engine(f'postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}')


# Load dataframe into PostgreSQL database
df.to_sql('customer', engine, if_exists='replace', index=False)

print("Data loaded into PostgreSQL database successfully!")