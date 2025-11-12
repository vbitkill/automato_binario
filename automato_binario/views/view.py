import tkinter as tk
from tkinter import ttk

class GUI_View:
    
    def __init__(self, root, controller):

        self.window: tk.Tk = root
        self.controller = controller
        self.window.geometry("1024x1024")
        self.window.title("Testador de Autômato")
        self.caixa_texto: tk.Label
        self.automaton_combobox: ttk.Combobox 

        self.setup()
        self.frame_topo()
        self.frame_principal()
        self.frame_rodape()

    def setup(self):
        
        self.style = ttk.Style()
        self.style.configure('Cinza.TFrame', background='#4F4F4F')
        self.style.configure('BrancoTexto.TLabel', background='#4F4F4F', foreground='white')

    def frame_topo(self):

        self.top_frame = ttk.Frame(self.window, height=50, style='Cinza.TFrame')
        self.top_frame.pack(fill='x', pady=1, side="top")
        self.top_frame.pack_propagate(False)

        self.title_label = ttk.Label(self.top_frame, text="Selecione o Autômato e clique em 'Testar'", font=("Helvetica", 14, "bold"), style='BrancoTexto.TLabel')
        self.title_label.place(x=10, y=10)

    def frame_principal(self):

        self.main_frame = ttk.Frame(self.window)
        self.main_frame.pack(padx=1, pady=1, fill="both", expand=True)

        
        self.label_combo = ttk.Label(self.main_frame, text="Selecione o Autômato:")
        self.label_combo.place(x=20, y=10)

        self.automaton_combobox = ttk.Combobox(self.main_frame, width=30, state="readonly")
        self.automaton_combobox.place(x=20, y=35)
        

        self.botao_1 = ttk.Button(self.main_frame, text="Testar", command=self.controller.acao_botao_1)
        self.botao_1.place(x=20, y=70)
        
        self.description_label = tk.Label(self.main_frame, text="", justify="left", anchor="nw", wraplength=250, foreground="#333333")
        self.description_label.place(x=600, y=20)
        
        self.caixa_texto = tk.Label(self.main_frame, text="...", justify="left", anchor="nw", wraplength=750)
        self.caixa_texto.place(x=20, y=130)

      
        self.input_mode = tk.StringVar(value='file')

        self.rb_file = ttk.Radiobutton(self.main_frame, text='Acessar banco de dados', variable=self.input_mode, value='file', command=self._on_mode_change)
        self.rb_file.place(x=290, y=50)

        self.rb_manual = ttk.Radiobutton(self.main_frame, text='Inserir manualmente', variable=self.input_mode, value='manual', command=self._on_mode_change)
        self.rb_manual.place(x=290, y=85)

      
        vcmd = (self.window.register(self._validate_binary_entry), '%P')
        self.manual_entry = ttk.Entry(self.main_frame, width=30, validate='key', validatecommand=vcmd)
        self.manual_entry.place(x=20, y=100)
        self.manual_entry.configure(state='disabled')

    def frame_rodape(self):

        self.bottom_frame = ttk.Frame(self.window, height=50, style='Cinza.TFrame')
        self.bottom_frame.pack(fill='x', pady=1, side="bottom")
        self.bottom_frame.pack_propagate(False)

        self.botao_2 = ttk.Button(self.bottom_frame, text="Limpar", command=self.controller.acao_botao_2)
        self.botao_2.place(x=20, y=10)


    def automaton_options(self, options: list[str]):

        self.automaton_combobox['values'] = options
        if options:
            self.automaton_combobox.current(0)
      
            self.update_description_for_current_selection()

      
        self.automaton_combobox.bind('<<ComboboxSelected>>', lambda e: self.update_description_for_current_selection())

    def set_automaton_descriptions(self, descriptions: dict[str, str]):
      
        self._automaton_descriptions = descriptions or {}

    def update_description_for_current_selection(self):
      
        selected = self.automaton_combobox.get()
        text = ""
        if hasattr(self, '_automaton_descriptions'):
            text = self._automaton_descriptions.get(selected, "")

        self.description_label.config(text=text)

    def _on_mode_change(self):
      
        mode = self.input_mode.get()
        if mode == 'manual':
            self.manual_entry.configure(state='normal')
        else:
            self.manual_entry.delete(0, tk.END)
            self.manual_entry.configure(state='disabled')

    def _validate_binary_entry(self, proposed_value: str) -> bool:
      
        if proposed_value == "":
            return True

        for ch in proposed_value:
            if ch not in ('0', '1'):
                
                return False
        return True

    def get_input_mode(self) -> str:
        
        return self.input_mode.get()

    def get_manual_word(self) -> str:
        
        return self.manual_entry.get().strip()

    def select_automaton(self) -> str:

        return self.automaton_combobox.get()

    def display_results(self, test_name: str, results: dict[str, bool]):

        self.caixa_texto.config(foreground="black")
        
        if not results:
            self.caixa_texto.config(text="Resultados limpos.")
            return
            
        try:
            max_len = max(len(word) for word in results.keys())
           
            output_text = f"--- Resultados ({test_name}) ---\n"
            
            for word, is_accepted in results.items():
                status = "Aceita" if is_accepted else "Rejeitada"
                output_text += f"Palavra: {word:<{max_len}} -> Status: {status}\n"
            
            self.caixa_texto.config(text=output_text)
        
        except ValueError:
             self.caixa_texto.config(text="Nenhum resultado para exibir.")

    def display_error(self, message: str):
    
        error_text = f"[ERRO]:\n{message}"
        self.caixa_texto.config(text=error_text, foreground="red")
        
    def Mainloop(self):
        
        self.window.mainloop()