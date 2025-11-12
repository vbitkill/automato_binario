"""Autômato: Termina com '10'"""
DESCRIPTION = "Aceita strings que terminam com a sequência '10'."
NAME = "Termina com '10'"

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
            if ch == '0':
                estado = 'q2'
            else:
                estado = 'q1'
        elif estado == 'q2':
            if ch == '0':
                estado = 'q0'
            else:
                estado = 'q1'

    return estado == 'q2'
