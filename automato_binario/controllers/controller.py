from models.model import Model_automato
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from views.view import GUI_View

class Controller_:
    
    def __init__(self, model: Model_automato, filepath: str):
        self._model = model
        self._filepath = filepath
        self._view: 'GUI_View' = None 

    def set_view(self, view: 'GUI_View'):
        
        self._view = view

    def acao_botao_1(self):
        if not self._view:
            return

        try:
            selected_test = self._view.select_automaton()
            if not selected_test:
                self._view.display_error("Por favor, selecione um teste no menu.")
                return

            mode = self._view.get_input_mode()

            if mode == 'manual':
                word = self._view.get_manual_word()
                if not word:
                    self._view.display_error("Por favor, digite uma palavra para testar.")
                    return

                if any(ch not in ('0', '1') for ch in word):
                    self._view.display_error("A palavra deve conter apenas os caracteres '0' e '1'.")
                    return

                result = self._model.test_single_word(word, test_name=selected_test)
                results = {word: result}

            else:
                words_to_check = self._model.load_words_from_file(self._filepath)
                results = self._model.test_word_list(words_to_check, test_name=selected_test)

            self._view.display_results(selected_test, results)

        except Exception as e:
            self._view.display_error(str(e))

    def acao_botao_2(self):
        
        if not self._view:
            return
        
        self._view.display_results("", {})