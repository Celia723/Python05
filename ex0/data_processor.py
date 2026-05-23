from abc import ABC, abstractmethod
from typing import Any, List, Tuple


class DataProcessor(ABC):

    def __init__(self):
        self._data: List[str] = []
        self._count: int = 0

    #comprobará si los datos de entrada son adecuados
    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass
    #procesará los datos de entrada.
    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass
    #generará los datos procesados.
    def output(self) -> tuple[int, str]:
        if not self._data:
            raise Exception("No data available") 
        value = self._data.pop(0)
        key = self._count
        self._count += 1
        return (self._count, value)
        
class   NumericProcessor(DataProcessor):
    
    def validate(self, data: str) -> bool:
        try:
            if (int(data) || float(data)):
                return True
        except ValueError:
            return False


class TextProcessor(DataProcessor):





if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")
    print()
    print("Testing Numeric Processor...")