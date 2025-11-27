# dags/sipd_pipeline.py
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
import subprocess
import os

DEFAULT_ARGS = {
    "owner": "intern",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
}

DAG_ID = "PIPELINE_SIPD_TO_SIPPP"

def run_script(path):
    """Run ETL scripts inside Airflow container."""
    import os
    # Change to ETL directory so relative imports work
    os.chdir("/opt/etl")
    
    # Prepare environment with Docker networking settings
    env = os.environ.copy()
    env.update({
        'PG_DSN': 'postgresql://dw_admin:dw_admin123?@postgres_dw:5432/sippp_db',
        'PG_DSN2': 'postgresql://dw_admin:dw_admin123?@postgres_dw:5432/warehouse',
        'MINIO_ENDPOINT': 'http://minio:9000',
        'SIPD_HTTP_ENDPOINT': 'http://host.docker.internal:2025/api/sipd',
    })
    
    # Run with stderr capture to see actual errors
    result = subprocess.run(["python", path], capture_output=True, text=True, env=env)
    if result.stdout:
        print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    if result.returncode != 0:
        raise Exception(f"Script failed with exit code {result.returncode}\nSTDERR: {result.stderr}")

with DAG(
    DAG_ID,
    default_args=DEFAULT_ARGS,
    start_date=datetime(2025, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["sipd","sippp", "bappenas", "etl", "pipeline"],
) as dag:

    # Load raw data from MinIO into staging
    task_load_minio = PythonOperator(
        task_id="API_CALL_DATA_TO_DATALAKE",
        python_callable=lambda: run_script("/opt/etl/data_to_datalake.py")
    )

    # Transform staging into SIPD
    task_staging_to_sipd = PythonOperator(
        task_id="LOAD_CALL_MINIO_TO_STAGING",
        python_callable=lambda: run_script("/opt/etl/load_minio_to_stagging.py")
    )

    # Generate SIPPP raw (enrichment)
    task_generate_sippp_raw = PythonOperator(
        task_id="GEN_CALL_SIPPP",
        python_callable=lambda: run_script("/opt/etl/generate_sippp.py")
    )

    # Take data from SIPPP to Data Warehouse
    sippp_to_warehouse = PythonOperator(
        task_id="SIPPP_TO_WAREHOUSE",
        python_callable=lambda: run_script("/opt/etl/sippp_to_warehouse.py")
    )



    # Define dependencies
    task_load_minio >> task_staging_to_sipd >> task_generate_sippp_raw >> sippp_to_warehouse
