import kivy
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window

from main import read_day

Window.size = (400, 600)

class Design(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)
        topgrid = GridLayout(rows=3, cols=1, spacing=10)
        data = read_day()
        date = data[0]
        litres = data[1]
        times = data[2]
        self.date = TextInput(text=date, font_size=45, readonly=True, halign="left", multiline=False)
        self.litres = TextInput(text=f"{str(litres)}L", font_size=45, readonly=True, halign="left", multiline=False)

        topgrid.add_widget(self.date)
        topgrid.add_widget(self.litres)
        self.add_widget(topgrid)

        bottomgrid = GridLayout(cols=1, spacing=3)
        for time in times:
            self.time = TextInput(
                text=str(time), font_size=28, readonly=True, halign="left", multiline=False
            )
            bottomgrid.add_widget(self.time)
        self.add_widget(bottomgrid)
            

class Water_Tracker(App):
    def build(self):
        return Design()

if __name__ == "__main__":
    Water_Tracker().run()