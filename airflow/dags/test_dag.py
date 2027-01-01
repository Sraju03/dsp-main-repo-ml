
from datetime import datetime

from airflow.sdk import dag, task


@dag(
    dag_id="test_dag",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
    tags=["testing"],
)
def test_dag():

    @task
    def start_task():
        print("Airflow DAG started successfully!")
        return "Hello from Airflow 3.4.1"

    @task
    def second_task(message: str):
        print(f"Received message: {message}")
        print("Second task executed successfully!")

    message = start_task()
    second_task(message)


test_dag()
