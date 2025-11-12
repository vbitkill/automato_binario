"""Autômato: É um múltiplo de 3 (em binário)
Estado representa resto mod 3: q0=0, q1=1, q2=2
"""
DESCRIPTION = "Aceita strings cujo valor binário é múltiplo de 3."
NAME = "É um múltiplo de 3 (em binário)"

def accept(word: str) -> bool:
    if not word:
        return False

    estado = 'q0'
    for ch in word:
        if ch not in ('0', '1'):
            return False

        if estado == 'q0':
            if ch == '0':
                estado = 'q0'
            else:
                estado = 'q1'
        elif estado == 'q1':
            if ch == '0':
                estado = 'q2'
            else:
                estado = 'q0'
        elif estado == 'q2':
            if ch == '0':
                estado = 'q1'
            else:
                estado = 'q2'

    return estado == 'q0'
