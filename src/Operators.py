SLOT_LIMIT = (4096-16) // 8 # cada página possui 4096 bytes, mas cada cabeçalho possui 16 bytes
                            # logo, temos 4080 bytes de informações que podem ser divididas em 8 slots de
                            # 510 bytes cada.
EMPTY_SLOT = bytearray(8)

class Operator:
    def open_register(self):
        pass

    def next_register(self):
        pass

    def close_register(self):
        pass


class SequentialScan(Operator):
    def __init__(self, buffer_pool, page_id):
        self.buffer_pool = buffer_pool
        self.page_id = page_id
        self.current_slot = 0
    
    def open_register(self) -> None:
        self.page = self.buffer_pool.fetch_page(self.page_id) #pega a página na MRam ou na Mdisco
        self.current_slot = 0

    def next_register(self) -> bytearray:
        while self.current_slot < SLOT_LIMIT:
            register = self.page.get_record(self.current_slot)
            
            if register == EMPTY_SLOT:
                self.current_slot +=1
                continue

            self.current_slot +=1
            return register
        return None

    def close_register(self):
        pass


class IndexScan(Operator):
    def __init__(self, buffer_pool, bplus_tree, key):
        self.buffer_pool = buffer_pool
        self.bplus_tree = bplus_tree
        self.key = key
        self.done = False

    def open_register(self) -> None:
        self.done = False

    def next_register(self):
        if self.done:
            return None
        self.done = True

        ptr = self.bplus_tree.search(self.key)
        if ptr is None:
            return None

        page_id = ptr // 1000
        slot = ptr % 1000

        page = self.buffer_pool.fetch_page(page_id)
        return page.get_record(slot)

    def close_register(self):
        pass


class Filter(Operator):
    def __init__(self, scanner: SequentialScan | IndexScan, column_id, expected_value):
        self.scanner = scanner
        self.column_id = column_id
        self.expected_value = expected_value

    def open_register(self):
        self.scanner.open_register()  
        
    def next_register(self):
        while True:
            register = self.scanner.next_register()
            if register is None:
                return None
            
            
            start = self.column_id * 4
            end = start + 4
            value_id = int.from_bytes(register[start:end], byteorder='big')
            
            if value_id == self.expected_value:
                return register

    def close_register(self):
        self.scanner.close_register() 