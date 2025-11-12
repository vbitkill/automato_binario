"""Autômato: Número de '1's é par"""
DESCRIPTION = "Aceita strings com um número par de '1'."
NAME = "Número de 1's é par"

def accept(word: str) -> bool:
    estado = 'q0'
    for ch in word:
        if ch not in ('0', '1'):
            return False

        if estado == 'q0':
            if ch == '1':
                estado = 'q1'
            else:
                estado = 'q0'
        elif estado == 'q1':
            if ch == '1':
                estado = 'q0'
            else:
                estado = 'q1'

    return estado == 'q0'
