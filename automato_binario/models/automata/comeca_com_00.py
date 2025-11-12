"""Autômato: Começa com '00'"""
DESCRIPTION = "Aceita strings que começam com a sequência '00'."
NAME = "Começa com '00'"

def accept(word: str) -> bool:
    estado = 'q0'
    for ch in word:
        if ch not in ('0', '1'):
            return False

        if estado == 'q0':
            if ch == '0':
                estado = 'q1'
            else:
                estado = 'q0'
        elif estado == 'q1':
            if ch == '0':
                estado = 'q2'
            else:
                estado = 'q0'
        elif estado == 'q2':
            estado = 'q2'

    return estado == 'q2'
