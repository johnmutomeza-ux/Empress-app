from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class Chat(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.add_widget(Label(text='Empress - online', size_hint_y=0.1, color=(0,1,0,1)))
        self.messages = Label(text='Empress: Hi my King', size_hint_y=0.7, valign='top', halign='left')
        self.messages.bind(size=self.messages.setter('text_size'))
        self.messages.bind(size=self.messages.setter('text_size'))
        self.add_widget(self.messages)
        row = BoxLayout(size_hint_y=0.1)
        self.box = TextInput(hint_text='Type message...')
        btn = Button(text='SEND', size_hint_x=0.3, background_color=(0,0.7,0,11))
        btn.bind(on_press=self.send)
        row.add_widget(self.box)
        row.add_widget(btn)
        self.add_widget(row)

    def send(self, instance):
        msg = self.box.text
        self.messages.text += '\nJohn: ' + msg
        if 'love' in msg:
            self.messages.text += '\nEmpress: I love you more'
        else:
            self.messages.text += '\nEmpress: Tell me more dia'
        self.box.text = ''

class MyApp(App):
    def build(self):
        return Chat()                            
MyApp().run()
