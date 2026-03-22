import json
import logging
import azure.functions as func

app = func.FunctionApp()

@app.sql_trigger(arg_name="todo",
                 table_name="ToDo",
                 connection_string_setting="SqlConnectionString")
def todo_trigger(todo: str) -> None:
    changed_rows = json.loads(todo)
    # order_id = changed_rows[0]['Item']['order']
    # print(order_id)
    logging.info("SQL Changes: %s", changed_rows)