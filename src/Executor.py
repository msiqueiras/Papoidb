from src.FileManager import FileManager

class Executor:
    def __init__(self, catalog, buffer_pool, bplus_tree):
        self.catalog = catalog
        self.buffer_pool = buffer_pool
        self.bplus_tree = bplus_tree

    def execute(self, tree: dict):
        op = tree["op"]
        
        if op == "CREATE":
            return self._execute_create(tree)
        elif op == "INSERT":
            return self._execute_insert(tree)
        elif op == "SELECT":
            return self._execute_select(tree)
        else:
            raise Exception("COMANDO DIGITADO INVÁLIDO.")

    def _execute_create(self, tree):
        table_name = tree["table_name"]
        columns = tree["columns"]
        self.catalog.add_table(table_name, 2, columns)

        return "OK"

    
