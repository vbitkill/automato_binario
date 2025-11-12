"""Autômato: Contém '11' como substring"""
DESCRIPTION = "Aceita strings que contêm a substring '11'."
NAME = "Contém '11'"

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
                estado = 'q2'
            else:
                estado = 'q0'
        elif estado == 'q2':
            estado = 'q2'

    return estado == 'q2'
