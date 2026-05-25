from abc import ABC, abstractmethod
from typing import Any, List, Tuple, Union


class DataProcessor(ABC):

    def __init__(self) -> None:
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
        return (key, value)
        
class   NumericProcessor(DataProcessor):
    
    def validate(self, data: Any) -> bool:
        # Caso 1: Es un número único (y descartamos bool)
        if isinstance(data, (int, float)) and not isinstance(data, bool):
            return True
        # Caso 2: Es una lista
        if (isinstance(data, list)):
            # Usamos una comprensión de lista con all() para revisar cada elemento
            return all(
                isinstance(x, (int, float)) and not isinstance(x, bool)
                for x in data
            )
            # Si no es ninguna de las dos cosas, no es válido
            return False

    def ingest(self, data: Union[int, float, List[Union[int, float]]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        
        if isinstance(data, (int, float)):
            self._data.append(str(data))
        else:
            self._data.extend(str(x) for x in data)


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if (isinstance(data, str)):
            return True
        if(isinstance(data, list)):
            return all(
                isinstance(s , str) for s in data
            )
        return False

    def ingest(self, data: Union[str, list[str]]) -> None:
        if not self.validate(data):
            raise ValueException("Improper text data")

        if isinstance(data, list):
            self._data.extend(data)  # ¡Python hace el bucle por ti y aplana la lista!
        else:
            self._data.append(data)  # Si es un solo string, lo añade normal


class LogProcessor(DataProcessor):
    
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return True
        
        if isinstance(data, list):
            return all(
                    isinstance(x, dict) in x for data
                )
        return False

    def ingest(self, data: Union[dict, list[dict]]) -> None:
     




if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")
    print()
    print("Testing Numeric Processor...")