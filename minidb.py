from src.FileManager import FileManager
from src.BufferPool import BufferPool
from src.BplusTree import BplusTree
from src.Catalog import Catalog
from src.Tokenizer import Tokenizer
from src.Parser import Parser
from src.Executor import Executor
import sys
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

def preprocessing(command_line: str):
    if command_line:
        tokenizer = Tokenizer()
        tokens = tokenizer.tokenize(command_line)

        parser = Parser(tokens)
        infos = parser.parse()

        return infos
    raise Exception("COMANDO VAZIO. DIGITE NOVAMENTE")

def main():
    fm = FileManager("minidb.db")
    bp = BufferPool(file_manager=fm, pool_size=10)
    cat = Catalog()
    bplus = BplusTree(nodes={})
    executor = Executor(catalog=cat, buffer_pool=bp, bplus_tree=bplus)
    
    command_line = input("Papoidb> ")
    while command_line.strip().lower() != "exit":
        if command_line.strip():
            try:
                infos = preprocessing(command_line)
                resultado = executor.execute(infos)
                print(resultado)
                logging.info("COMANDO OK.")
            except Exception as e:
                print(f"Erro: {e}")
        command_line = input("Papoidb> ")
    sys.exit(0)

if __name__ == '__main__':
    main()