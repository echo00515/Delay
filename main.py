#! /usr/bin/env /home/echo/Delay/bin/python 
from textual.app import App
from textual.screen import Screen
from textual.widgets import  Input, Static, Button ,Footer
from textual.containers import Vertical
from random import randint

# blending 
def gradient(text, start_color, end_color):
    text = str(text)
    result = ""
    for i, char in enumerate(text):
        t = i / max(len(text) - 1, 1)
        r = int(start_color[0] * (1 - t) + end_color[0] * t)
        g = int(start_color[1] * (1 - t) + end_color[1] * t)
        b = int(start_color[2] * (1 - t) + end_color[2] * t)
        result += f"[rgb({r},{g},{b})]{char}[rgb({r},{g},{b})]"
  #  result += "\033[0m"
    return result
start_color = (randint(0,255),randint(0,255),randint(0,255))
end_color = (randint(0,255),randint(0,255),randint(0,255))

# hoe
class Home(Screen):
    BINDINGS = [
            ]

    CSS_PATH = "style.css"
    def compose(self):
        with Vertical(id="HomeContainer"):
            yield Static(gradient("Delay and Casse Calculator!",(155,80,20),(0,255,55)),id="blendbutton")
            yield Button(gradient("Delay Screen",start_color,end_color),id="Delay_Button")
            yield Button(gradient("Filler Screen",start_color,end_color),id="Filler_Button")
            yield Button(gradient("Blower Screen",start_color,end_color),id="Blower_Button")
    def on_button_pressed(self,event: Button.Pressed) -> None:
        match event.button.id:
            case "Delay_Button":
                self.app.push_screen("Delay")
            case "Filler_Button":
                self.app.push_screen("CasseFiller")
            case "Blower_Button":
                self.app.push_screen("CasseBlower")
# delay screen
class Delay(Screen):
    BINDINGS = [
            ]
    SCC_PATG = "style.css"
    def compose(self):
        with Vertical(id="DelayContainer"):
            yield Static(gradient("Delay Screen",start_color,end_color),id="title")
            yield Input(placeholder="expected output",id="Expected_Output")
            yield Input(placeholder="actual output",id="Actual_Output")
            yield Static(gradient("delay",start_color,end_color),id="my_widget")
            yield Button(gradient("enter",start_color,end_color),id="my_button")
            yield Button(gradient("home",start_color,end_color),id="go_home")

        # formula (e-a).(t/e)
    def calculate_delay(self)-> float:
        try:
            time = 60
            expected_output = int(self.query_one("#Expected_Output").value)
            actual_output = int(self.query_one("#Actual_Output").value)
            delay = (expected_output-actual_output)*(time/expected_output)
            return delay
        except ValueError:
                     pass
    def on_button_pressed(self,event: Button.Pressed) -> None:
        match event.button.id:
            case "go_home":
                self.app.push_screen("home")
            case "my_button":
                try:
                    self.delay = self.calculate_delay()
                    self.query_one("#my_widget").update(f"{gradient(str(int(self.delay)),start_color,end_color)} min")
                except TypeError:
                    pass

# casse filler
class CasseFiller(Screen):
    def compose(self):
        with Vertical(id="FillerContainer"):
            yield Button("home",id="go_home")
    def on_button_pressed(self, event: Button.Pressed) -> None:
        match event.button.id:
            case "go_home":
                self.app.push_screen("home")
# casse blower
class CasseBlower(Screen):
    def compose(self):
        with Vertical(id="BlowerContainer"):
            yield Static(gradient("Casse Soufleuse",start_color, end_color),id="title")
            yield Input(placeholder="Compteure Bouteilles",id="CompteureBoutielles")
            yield Input(placeholder="Compteure E.Soufleuse",id="CompteureSoufleuse" )
            yield Input(placeholder="Perte Bouteilles",id="PerteBouteilles")
            yield Static(gradient("Perte Preformes",start_color,end_color),id="PertePreforms")
            yield Static(gradient("Casse Soufleuse",start_color,end_color),id="CassePreformes")
            yield Button(gradient("enter",start_color,end_color),id="enter")
            yield Button(gradient("home",start_color,end_color),id="go_home")
    def calculate_casse(self) -> float:
        try:
            compteure_bouteilles = int(self.query_one("#CompteureBoutielles").value)
            coumpteure_soufleuse = int(self.query_one("#CompteureSoufleuse").value)
            #perte_preformes = int(self.query_one("#PertePreforms").value)
            perte_bouteilles = int(self.query_one("#PerteBouteilles").value)
            get_perte_preformes = coumpteure_soufleuse - compteure_bouteilles
            soufleuse_casse = ((get_perte_preformes + perte_bouteilles) / coumpteure_soufleuse) * 100
            return get_perte_preformes,f"{soufleuse_casse:.2f}"
        except ValueError:
            pass
    def on_button_pressed(self, event: Button.Pressed) -> None:
        match event.button.id:
            case "go_home":
                self.app.push_screen("home")
            case "enter":
                try:
                    wasted_preform,blower_casse = self.calculate_casse()
                    self.query_one("#CassePreformes").update(f"{gradient(blower_casse,start_color,end_color)}")
                    self.query_one("#PertePreforms").update(f"{gradient(wasted_preform,start_color,end_color)}")
                except TypeError:
                    pass

class MyApp(App):
    def on_mount(self):
        # register all screens
        self.install_screen(Home(),name="home")
        self.install_screen(Delay(),name="Delay")
        self.install_screen(CasseFiller(),name="CasseFiller")
        self.install_screen(CasseBlower(),name="CasseBlower")
        # start with home screen 
        self.push_screen("home")


app = MyApp()
app.run()
