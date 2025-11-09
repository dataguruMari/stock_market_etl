from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from scripts.extract import extract_data
from scripts.transform import transform_data
from scripts.load import load_data

default_args = {
    'owner': 'airflow',
    'retries': 3,
    'retry_delay': timedelta(minutes=5)
}

with DAG(
    dag_id='stock_etl_dag',
    default_args=default_args,
    start_date=datetime(2025, 10, 14),
    schedule_interval='@daily',
    catchup=False,
    tags=['etl', 'stock']
) as dag:

    def extract_task(**kwargs):
        data = extract_data()
        kwargs['ti'].xcom_push(key='raw_data', value=data)

    def transform_task(**kwargs):
        raw_data = kwargs['ti'].xcom_pull(key='raw_data', task_ids='extract')
        df = transform_data(raw_data)
        kwargs['ti'].xcom_push(key='clean_data', value=df.to_json())

    def load_task(**kwargs):
        import pandas as pd
        df_json = kwargs['ti'].xcom_pull(key='clean_data', task_ids='transform')
        df = pd.read_json(df_json)
        load_data(df)

    extract = PythonOperator(
        task_id='extract',
        python_callable=extract_task
    )

    transform = PythonOperator(
        task_id='transform',
        python_callable=transform_task
    )

    load = PythonOperator(
        task_id='load',
        python_callable=load_task
    )

    extract >> transform >> load
