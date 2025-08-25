import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button


class MovieApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        # Widgets principais
        self.title_label = Label(text="Sugestão de Filmes", font_size=24, size_hint=(1, 0.2))
        self.text_input = TextInput(hint_text="Digite seu nome...", font_size=18, size_hint=(1, 0.15), multiline=False)
        self.spinner = Spinner(text="Escolha um gênero", values=("Ação", "Comédia", "Animação"), size_hint=(1, 0.15), font_size=18)
        self.button_sugerir = Button(text="Sugerir Filme", size_hint=(1, 0.15), background_color=(0, 0.6, 0.2, 1), color=(1, 1, 1, 1))
        self.button_limpar = Button(text="Limpar", size_hint=(1, 0.15), background_color=(0.8, 0, 0, 1), color=(1, 1, 1, 1))
        self.message_label = Label(text="", font_size=20, size_hint=(1, 0.3))

        # Eventos
        self.button_sugerir.bind(on_press=self.sugerir_filme)
        self.button_limpar.bind(on_press=self.limpar_campos)

        # Adiciona ao layout
        for widget in [self.title_label, self.text_input, self.spinner, self.button_sugerir, self.button_limpar, self.message_label]:
            layout.add_widget(widget)

        # Banco de filmes
        self.filmes = {
            "Ação": [("Matrix", 1999), ("John Wick", 2014), ("Mad Max: Estrada da Fúria", 2015)],
            "Comédia": [("As Branquelas", 2004), ("Todo Mundo em Pânico", 2000), ("Se Beber, Não Case", 2009)],
            "Animação": [("Toy Story", 1995), ("Shrek", 2001), ("Divertida Mente", 2015)]
        }
        return layout

    def sugerir_filme(self, instance):
        nome, genero = self.text_input.text.strip(), self.spinner.text
        if not nome:
            self.message_label.text = " Digite seu nome antes de continuar."
        elif genero == "Escolha um gênero":
            self.message_label.text = " Selecione um gênero de filme."
        else:
            filme, ano = random.choice(self.filmes[genero])
            self.message_label.text = f"Olá, {nome}! Sua sugestão de filme de {genero} é: {filme} ({ano})."

    def limpar_campos(self, instance):
        self.text_input.text, self.spinner.text, self.message_label.text = "", "Escolha um gênero", ""


if __name__ == "__main__":
    MovieApp().run()
