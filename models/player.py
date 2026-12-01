import random
from dataclasses import dataclass, field

ATTRIBUTES = (
    "Finalização",
    "Passe",
    "Drible",
    "Ritmo",
    "Físico",
    "Mentalidade",
    "Frieza",
)

POSITIONS = ("CA", "PE", "PD", "MAT")

FIXED_55_BY_POSITION: dict[str, set[str]] = {
    "PE": {"Físico", "Mentalidade", "Frieza"},
    "PD": {"Físico", "Mentalidade", "Frieza"},
    "CA": {"Passe", "Drible", "Mentalidade"},
    "MAT": {"Físico", "Frieza", "Ritmo"},
}


def generate_base_attributes(position: str) -> dict[str, int]:
    fixed_55 = FIXED_55_BY_POSITION.get(position, set())
    attrs: dict[str, int] = {}
    for attr in ATTRIBUTES:
        if attr in fixed_55:
            attrs[attr] = 55
        else:
            attrs[attr] = random.randint(55, 62)
    return attrs


def calculate_overall(attributes: dict[str, int]) -> int:
    if not attributes:
        return 55
    return round(sum(attributes.values()) / len(attributes))


def detect_role(position: str, attributes: dict[str, int]) -> str:
    fin = attributes["Finalização"]
    pas = attributes["Passe"]
    dri = attributes["Drible"]
    pac = attributes["Ritmo"]
    phy = attributes["Físico"]
    com = attributes["Frieza"]

    if position in ("PE", "PD"):
        if pas >= pac + 5:
            return "Ponta Associativo"
        if pac >= pas + 5:
            return "Ponta Explosivo"
        return "Ponta Equilibrado"

    if position == "CA":
        if fin >= pac + 5 and fin >= dri + 5 and com >= pac + 5 and com >= dri + 5:
            return "Camisa 9"
        if pac >= fin + 5 and pac >= com + 5 and dri >= fin + 5 and dri >= com + 5:
            return "Centroavante de Mobilidade"
        if pas >= fin + 5 and pas >= pac + 5 and dri >= fin + 5 and dri >= pac + 5:
            return "Centroavante de Criação"
        return "Centroavante Equilibrado"

    if position == "MAT":
        if fin >= phy + 5 and fin >= pac + 5 and com >= phy + 5 and com >= pac + 5:
            return "Meia Finalizador"
        if pas >= fin + 5 and pas >= com + 5 and dri >= fin + 5 and dri >= com + 5:
            return "Meia Construtor"
        if dri >= fin + 5 and dri >= com + 5 and pac >= fin + 5 and pac >= com + 5:
            return "Meia Driblador"
        return "Meia Equilibrado"

    return "Jogador"


@dataclass
class Player:
    name: str
    position: str
    attributes: dict[str, int]
    club: str | None = None
    is_alive: bool = True
    role: str = field(init=False)
    overall: int = field(init=False)

    def __post_init__(self) -> None:
        self.role = detect_role(self.position, self.attributes)
        self.overall = calculate_overall(self.attributes)