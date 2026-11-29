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
    
    def open_register(self):
        pass

    def next_register(self):
        pass

    def close_register(self):
        pass