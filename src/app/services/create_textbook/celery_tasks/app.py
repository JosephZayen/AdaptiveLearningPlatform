from celery import Celery
import time
#from ..core.mapper import gen_textbook

app = Celery("tasks", broker="redis://localhost")

"""
@app.task
def generate_textbook(chapters_str: str,    identity: str,  textbook_name: str):
    return gen_textbook(chapters_str=chapters_str, identity=identity,  textbook_name=textbook_name)
"""

@app.task
def add2(first: int, second: int):
    time.sleep(30)
    return first + second

