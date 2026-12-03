import random

CLIMAS_DISPONIVEIS: tuple[tuple[str, int], ...] = (
    ("Céu limpo", 25),
    ("Ensolarado", 28),
    ("Nublado", 21),
    ("Chuva leve", 18),
    ("Tempo abafado", 27),
    ("Noite amena", 20),
)


def sortear_clima() -> str:
    condicao, temp_base = random.choice(CLIMAS_DISPONIVEIS)
    variacao = random.randint(-2, 2)
    temperatura = temp_base + variacao
    return f"{condicao} • {temperatura}°C"