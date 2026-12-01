from src.FileManager import FileManager
import struct

class Executor:
    def __init__(self, catalog, buffer_pool, bplus_tree):
        self.catalog = catalog
        self.buffer_pool = buffer_pool
        self.bplus_tree = bplus_tree

    def _execute_create(self, tree):
        table_name = tree["table_name"]
        columns = tree["columns"]
        self.catalog.add_table(table_name, 2, columns)

        if columns:
            self.catalog.add_index(table_name, columns[0]["name"])

        return "OK"   

    def _execute_insert(self, tree):

        table_name = tree["table_name"]
        values = tree["values"]
        table_info = self.catalog.search_table(table_name)
        page_id = table_info["first_page"] 
        page = self.buffer_pool.fetch_page(page_id)

        key = values[0]
        
        #VERIFICA SE A CHAVE JÁ EXISTE ANTES DE INSERIR
        if self.bplus_tree.search(key) is not None:
            return f"ERRO: Chave '{key}' JÁ EXISTE NA TABELA."
        
        #Se não existe, insere no M1
        id_bytes = struct.pack(">I", key)
        nome_bytes = values[1].encode("utf-8").ljust(4, b'\x00')
        record_bytes = id_bytes + nome_bytes

        slot = self.bplus_tree.root.getNumKeys()
        page.insert_record(slot, record_bytes)
            
        ptr_solo = (page_id * 1000) + slot
        self.bplus_tree.insert(key, ptr_solo)

        return "OK 1"

    def _execute_select(self, tree):
        table_name = tree["table_name"]
        columns = tree["columns"]
        where = tree["where"]

        table_info = self.catalog.search_table(table_name)

        
        if where is not None:
            from src.Operators import IndexScan
            
            
            scan = IndexScan(self.buffer_pool, self.bplus_tree, where["value"])
            scan.open_register()
            record_bytes = scan.next_register()
            scan.close_register()
            
            if record_bytes is None:
                return "NENHUM REGISTRO ENCONTRADO."
            
            
            id_lido = struct.unpack(">I", record_bytes[0:4])[0]
            nome_lido = record_bytes[4:8].decode("utf-8").strip('\x00')
            return f"{id_lido}|{nome_lido}"
        
        # SELECT sem WHERE -> Varredura Sequencial
        from src.Operators import SequentialScan
        
        scan = SequentialScan(self.buffer_pool, table_info["first_page"])
        scan.open_register()
        
        resultados = []
        while True:
            registro = scan.next_register()
            if registro is None:
                break
            
            # Formata o registro (ID|Nome)
            id_lido = struct.unpack(">I", registro[0:4])[0]
            nome_lido = registro[4:8].decode("utf-8").strip('\x00')
            resultados.append(f"{id_lido}|{nome_lido}")
        
        scan.close_register()
        
        if resultados:
            return "\n".join(resultados)
        return "NENHUM REGISTRO ENCONTRADO."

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
