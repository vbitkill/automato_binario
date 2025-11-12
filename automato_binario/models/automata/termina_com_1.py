"""Autômato: Termina com '1'
Este módulo implementa a função `accept(word)` e declara `DESCRIPTION`.
"""
DESCRIPTION = "Aceita strings binárias que terminam com '1'."
NAME = "Termina com '1'"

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
                estado = 'q0'
            else:
                estado = 'q1'

    return estado == 'q1'
