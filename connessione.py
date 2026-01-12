import datetime
from dataclasses import dataclass
from model.rifugio import Rifugio


@dataclass
class Connessione:
    id: int
    r1: Rifugio
    r2: Rifugio
    distanza: float
    difficolta: str
    durata: datetime.time
    anno: int

    def __str__(self):
        return (f"Connessione: {self.r1.nome} - {self.r2.nome}, "
                f"distanza: {self.distanza} km, difficoltà: {self.difficolta}, "
                f"tempo: {self.durata}")

    def __repr__(self):
        return (f"Connessione: {self.r1.nome} - {self.r2.nome}, "
                f"distanza: {self.distanza} km, difficoltà: {self.difficolta}, "
                f"tempo: {self.durata}")