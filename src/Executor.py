from src.FileManager import FileManager
import struct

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

    def _execute_insert(self, tree):
        table_name = tree["table_name"]
        values = tree["values"]
        table_info = self.catalog.search_table(table_name)
        page_id = table_info["first_page"] 
        page = self.buffer_pool.fetch_page(page_id)

        key = values[0]
        id_bytes = struct.pack(">I", key)
        nome_bytes = values[1].encode("utf-8").ljust(4, b'\x00')
        record_bytes = id_bytes + nome_bytes

        slot = 0
        page.insert_record(slot, record_bytes)

        ptr_solo = (page_id * 1000) + slot
        self.bplus_tree.insert(key, ptr_solo)

        return "OK 1"

    def 