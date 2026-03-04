import csv
import os

TASK_FILE = "task_tracker.csv"

def add_task(account_id,status):

    exists = os.path.exists(TASK_FILE)

    with open(TASK_FILE,"a",newline="") as f:

        writer = csv.writer(f)

        if not exists:
            writer.writerow(["account_id","status"])

        writer.writerow([account_id,status])