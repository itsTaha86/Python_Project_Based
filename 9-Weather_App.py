from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.spinner import Spinner
from kivy.uix.anchorlayout import AnchorLayout


class MainApp(App):
    def build(self):
        main_layout = BoxLayout(orientation="vertical")
        left_layout = AnchorLayout(anchor_x='left', anchor_y='top')
        right_layout = AnchorLayout(anchor_x='right', anchor_y='top')
        right_box_layout = BoxLayout(orientation="vertical", padding=10)

        cities = [
            "Tehran", "Isfahan", "Mashhad", "Tabriz", "Yazd", "BandarAbbas",
        ]


        #Widgets
        weather_data = {
            'Temperatur':30,
            'Humidity':50,
            'Air pollution index': 130
        }
        self.show_temp = Label(text=str(f"Temperature: {weather_data["Temperatur"]}"), font_size=24)
        self.show_hum = Label(text=str(f"Humidity: {weather_data["Humidity"]}"), font_size=24)
        self.show_api = Label(text=str(f"Air pollution index: {weather_data["Air pollution index"]}"), font_size=24)


        self.city = Spinner(
            text="Choose your city",
            values=cities,
            size_hint=(None, None),
            size=(300,100),
        )



        #Add widgets to layout
        right_box_layout.add_widget(self.show_temp)
        right_box_layout.add_widget(self.show_hum)
        right_box_layout.add_widget(self.show_api)
        right_layout.add_widget(right_box_layout)
        left_layout.add_widget(self.city)
        main_layout.add_widget(left_layout)
        main_layout.add_widget(right_layout)
        return main_layout
    


if __name__ == "__main__":
    MainApp().run()