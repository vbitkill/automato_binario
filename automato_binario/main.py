"""
Victor Thiago Barbosa | RA: 05222-021
Gabriel Romão Ikegami | RA: 05222-032
"""

import tkinter as tk
import os
from models.model import Model_automato
from views.view import GUI_View
from controllers.controller import Controller_


if __name__ == "__main__":

    # Caminho correto do arquivo de banco de dados
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATABASE_FILE = os.path.join(BASE_DIR, "palavras_binarias.db")
    
    model = Model_automato()
    
    controller = Controller_(model, DATABASE_FILE)
    
    root = tk.Tk()
    
    view = GUI_View(root, controller)
    
    controller.set_view(view)

    view.set_automaton_descriptions(model.get_automaton_descriptions())
    
    automaton_names = model.get_automaton_names()
    view.automaton_options(automaton_names)
    
    root.mainloop()
