#! /usr/bin/env /home/echo/Delay/bin/python 
from textual.app import App
from textual.scrollbar import ScrollBar
from textual.screen import Screen
from textual.widgets import  Input, Static, Button ,Footer
from textual.containers import Vertical, VerticalScroll, Center 
from random import randint
import time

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

def reset_colors():
    global start_color, end_color
    start_color = (randint(0,255),randint(0,255),randint(0,255))
    end_color = (randint(0,255),randint(0,255),randint(0,255))
reset_colors()
# home
class Home(Screen):
    BINDINGS = [
        ("s","colors_in_use","show colors in use"),
        ("h","hide_colors_in_use","hide colors in use"),
        ("r","reset_colors","reset colors"),
            ]

    CSS_PATH = "style.css"
    def compose(self):
        with Vertical(id="HomeContainer"):
            yield Static(gradient("Delay and Casse Calculator!",end_color,start_color),id="blendbutton")
            yield Button(gradient("Delay Screen",start_color,end_color),id="Delay_Button")
            yield Button(gradient("Filler Screen",end_color,start_color),id="Filler_Button")
            yield Button(gradient("Blower Screen",start_color,end_color),id="Blower_Button")
            yield Button(gradient("EXIT", end_color,start_color),id="Exit")
        with Center(id="HomeSubContainer"):
            yield Static(id="ColorsInUse")
    def on_button_pressed(self,event: Button.Pressed) -> None:
        match event.button.id:
            case "Delay_Button":
                self.app.push_screen("Delay")
            case "Filler_Button":
                self.app.push_screen("CasseFiller")
            case "Blower_Button":
                self.app.push_screen("CasseBlower")
            case "Exit":
                self.app.exit()
    def action_colors_in_use(self):
        self.query_one("#ColorsInUse").update(f"{gradient(f"start_color: {start_color}  end_color: {end_color}", end_color, start_color)}")
    def action_hide_colors_in_use(self):
        self.query_one("#ColorsInUse").update("")
    def action_reset_colors(self):
        reset_colors()
        self.refresh(recompose=True)
    def action_exit_app(self):
        self.app.exit()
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
        with VerticalScroll(id="FillerContainer"):
            yield Static(gradient("FILLER CASSE!",start_color,end_color),id="title")
            yield Input(placeholder="E.SOUT",id="ESout")
            yield Input(placeholder="NIVEAU REMPLISSAGE",id="NiveauRemplissage")
            yield Input(placeholder="MQ BOUCHON",id="MqBouchon")
            yield Input(placeholder="CUMUL CASSE 2",id="CumulCasse")
            yield Static(gradient("CUMUL CASSE 1",end_color,start_color), id="CumulCasse1")
            yield Static(gradient("CUMUL CASSE 2",start_color,end_color), id="CumulCasse2")
            yield Static(gradient("E.SOUT C1 C2",end_color,start_color),id="ESoutC1C2")
            yield Static(gradient("CASSE",start_color,end_color), id="FillerCasse")
            yield Button(gradient("enter",end_color,start_color),id="enter")
            yield Button(gradient("home",start_color,end_color),id="go_home")
    def calculate_filler_casse(self) -> float:
        try:
            cumulcasse1 = int(self.query_one("#NiveauRemplissage").value) + int(self.query_one("#MqBouchon").value)
            cumulcasse2 = int(self.query_one("#CumulCasse").value)
            esoutc1c2 = int(self.query_one("#ESout").value) - (cumulcasse1 + cumulcasse2)
            fillercasse = ((cumulcasse1 + cumulcasse2) / esoutc1c2) * 100
            return cumulcasse1, cumulcasse2, esoutc1c2, f"{fillercasse:.2f}"
        except ValueError:
            pass

    def on_button_pressed(self, event: Button.Pressed) -> None:
        match event.button.id:
            case "go_home":
                self.app.push_screen("home")
            case "enter":
                try:
                    cumulcasse1,cumulcasse2, esoutc1c2, fillercasse = self.calculate_filler_casse()
                    self.query_one("#CumulCasse1").update( f" {gradient("CUMUL 1: "+str(cumulcasse1), start_color,end_color)}")  

                    self.query_one("#CumulCasse2").update(f"{gradient("CUMUL 2: "+str(cumulcasse2), end_color,start_color)}")
                    self.query_one("#ESoutC1C2").update(f"{gradient("E.SOUT C1 C2: "+str(esoutc1c2), start_color,end_color)}")
                    self.query_one("#FillerCasse").update(f"{gradient("FiLLER CASSE: "+str(fillercasse), end_color,start_color)}")
                except TypeError:
                    pass

# casse blower
class CasseBlower(Screen):
    def compose(self):
        with VerticalScroll(id="BlowerContainer"):
            yield Static(gradient("Casse Soufleuse",start_color, end_color),id="title")
            yield Input(placeholder="Compteure Bouteilles",id="CompteureBoutielles")
            yield Input(placeholder="Preform Rejected",id="PreformRejected")
            yield Input(placeholder="Preform Not Inserted",id="PreformeNonInsorie")
            yield Input(placeholder="bottles rejected",id="PerteBouteilles")
            yield Input(placeholder="Bottles Picked Up",id="BouteillesPrelevee")
            yield Static(gradient("Sum Preform",start_color,end_color),id="PertePreforms")
            yield Static(gradient("Sum Bottles",end_color,start_color),id="SumBottles")
            yield Static(gradient("Casse Soufleuse",start_color,end_color),id="CassePreformes")
            yield Static(gradient("sum",start_color,end_color),id="Sum")
            yield Button(gradient("enter",start_color,end_color),id="enter")
            yield Button(gradient("home",start_color,end_color),id="go_home")
    def calculate_casse(self) -> float:
        try:
            compteure_bouteilles = int(self.query_one("#CompteureBoutielles").value)
            preform_rejected = int(self.query_one("#PreformRejected").value)
            perte_bouteilles = int(self.query_one("#PerteBouteilles").value) + int(self.query_one("#BouteillesPrelevee").value)
            preforme_non_inser = int(self.query_one("#PreformeNonInsorie").value)
            get_perte_preformes = preform_rejected + preforme_non_inser
            soufleuse_casse = ((get_perte_preformes + perte_bouteilles) / compteure_bouteilles) * 100
            sum = compteure_bouteilles + perte_bouteilles + get_perte_preformes
            return get_perte_preformes,perte_bouteilles,f"{soufleuse_casse:.2f}",sum
        except ValueError:
            pass
    def on_button_pressed(self, event: Button.Pressed) -> None:
        match event.button.id:
            case "go_home":
                self.app.push_screen("home")
            case "enter":
                try:
                    wasted_preform,sum_bottles,blower_casse, sum = self.calculate_casse()
                    self.query_one("#CassePreformes").update(f"{gradient("casse: "+blower_casse,start_color,end_color)}%")
                    self.query_one("#PertePreforms").update(f"{gradient("Sum Preform: "+ str(wasted_preform),start_color,end_color)}")
                    self.query_one("#SumBottles").update(f"{gradient("Sum Bottles: "+ str(sum_bottles),end_color, start_color)}")
                    self.query_one("#Sum").update(f"{gradient("sum: "+ str(sum), end_color, start_color)}")
                except TypeError:
                    pass

class MyApp(App):
    BINDINGS=[
            ("q","exit","exit")
            ]
    def on_mount(self):
        # register all screens
        self.install_screen(Home(),name="home")
        self.install_screen(Delay(),name="Delay")
        self.install_screen(CasseFiller(),name="CasseFiller")
        self.install_screen(CasseBlower(),name="CasseBlower")
        # start with home screen 
        self.push_screen("home")
    def action_exit(self):
        self.app.exit()


app = MyApp()
app.run()
