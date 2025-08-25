from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta


default_args = {
    'owner': 'DeepTechReady',
    'retries': 5,
    'retry_delay': timedelta(minutes=2)
}

# Step 1
def say_hello():
    print("Hello, Airflow!")

# Step 2
def say_goodbye():
    print("Goodbye, Airflow!")

# Step 3
def greet(name, age):
    if age < 2:
        category = "an infant"
    elif age < 18:
        category = "a child"
    else:
        category = "mature"
    
    print(f"Hello, {name}! You are {age} years old, and you are {category}.")

with DAG(
    dag_id="learn_python_operator",
    start_date=datetime(2025, 8, 10),
    schedule="@daily",  # Run once every day
    catchup=False,
) as dag:

    task1 = PythonOperator(
        task_id="hello_task",
        python_callable=say_hello
    )

    task2 = PythonOperator(
        task_id="goodbye_task",
        python_callable=say_goodbye
    )

    greet_task = PythonOperator(
        task_id="greet_alex",
        python_callable=greet,
        op_kwargs={"name": "Alex", "age":21}
    )
    task1 
    # >> greet_task >> task2


