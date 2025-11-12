import os
import pkgutil
import importlib
import sqlite3


class Model_automato:

    def __init__(self):

        self.automata = {}
        self._handlers = {}

        try:
            import models.automata as automata_pkg
            for finder, module_name, ispkg in pkgutil.iter_modules(automata_pkg.__path__):
                full_name = f"models.automata.{module_name}"
                mod = importlib.import_module(full_name)
                name = getattr(mod, 'NAME', module_name)
                description = getattr(mod, 'DESCRIPTION', '')
                accept_fn = getattr(mod, 'accept', None)
                if accept_fn is None:
                    continue

                self.automata[name] = {'description': description}
                self._handlers[name] = accept_fn
        except Exception:
            pass

    def get_automaton_descriptions(self) -> dict[str, str]:

        desc = {}
        for name, data in self.automata.items():
            d = data.get('description', '')
            desc[name] = d
        return desc

    def get_automaton_names(self) -> list[str]:
        return sorted(self.automata.keys())


    def _process_word_by_name(self, word: str, test_name: str) -> bool:

        for ch in word:
            if ch not in ('0', '1'):
                return False

        handler = self._handlers.get(test_name)
        if handler is None:
            raise ValueError(f"Teste desconhecido: {test_name}")

        return handler(word)

    def _create_db_from_txt(self, db_path: str) -> None:

        base_txt = os.path.splitext(db_path)[0] + ".txt"
        candidates = [base_txt, "palavras_binarias.txt"]

        txt_path = None
        for c in candidates:
            if os.path.exists(c):
                txt_path = c
                break

        if txt_path is None:
            raise FileNotFoundError(
                f"Banco '{db_path}' não existe e nenhum arquivo .txt foi encontrado para popular (procurado: {candidates})."
            )

        with open(txt_path, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f]
        words = []
        for line in lines:
            if not line:
                continue

            if all(ch in ('0', '1') for ch in line):
                words.append(line)

        db_dir = os.path.dirname(os.path.abspath(db_path))
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir, exist_ok=True)

        conn = sqlite3.connect(db_path)
        try:
            cur = conn.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS words (word TEXT NOT NULL)")
            if words:
                unique_words = list(dict.fromkeys(words))
                cur.executemany("INSERT INTO words (word) VALUES (?)", [(w,) for w in unique_words])
            conn.commit()
        finally:
            conn.close()

    def load_words_from_file(self, filepath: str) -> list[str]:

        _, ext = os.path.splitext(filepath or "")
        if ext.lower() == ".db":
            if not os.path.exists(filepath):
                self._create_db_from_txt(filepath)

            conn = sqlite3.connect(filepath)
            try:
                cur = conn.cursor()
                cur.execute("SELECT word FROM words")
                rows = cur.fetchall()
                words = [r[0].strip() for r in rows if r and r[0] is not None]
                return [w for w in words if w]
            except sqlite3.OperationalError as e:
                raise ValueError("Banco de dados inválido ou tabela 'words' ausente.") from e
            finally:
                conn.close()

        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Arquivo não encontrado em: {filepath}")
            
        with open(filepath, 'r', encoding='utf-8') as f:
            words = [line.strip() for line in f.readlines()]
            return [word for word in words if word]

    def test_word_list(self, words: list[str], test_name: str) -> dict[str, bool]:
        try:
            _ = self.automata[test_name]
        except KeyError:
            raise ValueError(f"Teste desconhecido: {test_name}")

        results = {}
        for word in words:
            results[word] = self._process_word_by_name(word, test_name)
        return results

    def test_single_word(self, word: str, test_name: str) -> bool:
        try:
            _ = self.automata[test_name]
        except KeyError:
            raise ValueError(f"Teste desconhecido: {test_name}")

        return self._process_word_by_name(word, test_name)