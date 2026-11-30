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