class SemanticError(Exception):
    pass

class Catalog:
    def __init__(self):
        self.tables = {}

    def search_table(self, table_name: str) -> dict:
        if table_name not in self.tables:
            raise SemanticError(f"A TABELA '{table_name}' NÃO EXISTE NO DISCO")

        return self.tables[table_name]

    def add_table(self, name: str, first_page: int, columns: list):
        self.tables[name] = {
            "first_page": first_page,
            "columns": columns
        }

        