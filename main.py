
from kivy.app import App
from kivy.lang import Builder
from kivy.properties import BooleanProperty, ListProperty, StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.anchorlayout import AnchorLayout
from kivy.graphics import Color, RoundedRectangle
from kivy.core.window import Window
from kivy.metrics import dp


KV = """
#:import dp kivy.metrics.dp

<RootWidget>:
    orientation: "vertical"
    canvas.before:
        Color:
            rgba: app.bg_color
        Rectangle:
            pos: self.pos
            size: self.size

    BoxLayout:
        size_hint_y: None
        height: dp(65)
        padding: dp(15), dp(5)
        spacing: dp(10)
        canvas.before:
            Color:
                rgba: app.panel_color
            Rectangle:
                pos: self.pos
                size: self.size

        Label:
            text: "Wonders Connect"
            color: app.text_color
            bold: True
            font_size: "20sp"
            halign: "left"
            valign: "middle"
            text_size: self.size

        Button:
            text: "☀" if app.dark_mode else "☾"
            size_hint_x: None
            width: dp(48)
            background_normal: ""
            background_color: app.accent_color
            on_release: app.toggle_theme()

    ScreenManager:
        id: screens

        Screen:
            name: "chats"

            BoxLayout:
                orientation: "vertical"
                padding: dp(14)
                spacing: dp(10)

                Label:
                    text: "Your conversations"
                    size_hint_y: None
                    height: dp(40)
                    color: app.text_color
                    font_size: "19sp"
                    bold: True
                    halign: "left"
                    text_size: self.size

                Button:
                    text: "Alex     •     Hey! Welcome to Wonders."
                    size_hint_y: None
                    height: dp(65)
                    background_normal: ""
                    background_color: app.card_color
                    color: app.text_color
                    on_release: root.open_chat("Alex")

                Button:
                    text: "John     •     See you tomorrow!"
                    size_hint_y: None
                    height: dp(65)
                    background_normal: ""
                    background_color: app.card_color
                    color: app.text_color
                    on_release: root.open_chat("John")

                Button:
                    text: "Support     •     Welcome to our app."
                    size_hint_y: None
                    height: dp(65)
                    background_normal: ""
                    background_color: app.card_color
                    color: app.text_color
                    on_release: root.open_chat("Support")

                Widget:

                Label:
                    text: "Wonders Connect | Prototype v1.0"
                    size_hint_y: None
                    height: dp(30)
                    color: app.muted_color
                    font_size: "12sp"

        Screen:
            name: "chat"

            BoxLayout:
                orientation: "vertical"
                padding: dp(12)
                spacing: dp(8)

                BoxLayout:
                    size_hint_y: None
                    height: dp(45)

                    Button:
                        text: "‹ Chats"
                        size_hint_x: None
                        width: dp(90)
                        background_normal: ""
                        background_color: app.accent_color
                        on_release: root.go_home()

                    Label:
                        text: root.current_chat
                        color: app.text_color
                        bold: True
                        font_size: "18sp"

                ScrollView:
                    do_scroll_x: False

                    BoxLayout:
                        id: message_list
                        orientation: "vertical"
                        size_hint_y: None
                        height: self.minimum_height
                        spacing: dp(8)
                        padding: dp(4)

                BoxLayout:
                    size_hint_y: None
                    height: dp(52)
                    spacing: dp(6)

                    TextInput:
                        id: message_input
                        hint_text: "Write a message..."
                        multiline: False
                        foreground_color: app.text_color
                        hint_text_color: app.muted_color
                        background_normal: ""
                        background_active: ""
                        background_color: app.card_color
                        padding: dp(12), dp(14)
                        on_text_validate: root.send_message()

                    Button:
                        text: "Send"
                        size_hint_x: None
                        width: dp(75)
                        background_normal: ""
                        background_color: app.accent_color
                        on_release: root.send_message()
"""


class MessageBubble(Label):
    def __init__(self, message, bubble_color, **kwargs):
        super().__init__(**kwargs)

        self.text = message
        self.color = (1, 1, 1, 1)
        self.font_size = "15sp"
        self.halign = "left"
        self.valign = "middle"
        self.padding = (dp(12), dp(8))

        self.size_hint = (None, None)
        self.width = min(Window.width * 0.78, dp(300))
        self.text_size = (self.width - dp(24), None)
        self.height = dp(48)

        with self.canvas.before:
            Color(rgba=bubble_color)
            self.bg = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[dp(12)]
            )

        self.bind(pos=self.update_bg)
        self.bind(size=self.update_bg)
        self.bind(texture_size=self.update_height)

    def update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size

    def update_height(self, *args):
        self.height = max(dp(44), self.texture_size[1] + dp(16))


class RootWidget(BoxLayout):
    current_chat = StringProperty("Alex")

    def open_chat(self, name):
        self.current_chat = name

        chat_screen = self.ids.screens.get_screen("chat")
        message_list = chat_screen.ids.message_list
        message_list.clear_widgets()

        demos = {
            "Alex": [
                "Hey! Welcome to Wonders.",
                "This is a demo conversation."
            ],
            "John": [
                "See you tomorrow!",
                "Have a great day."
            ],
            "Support": [
                "Welcome to our app.",
                "Thanks for testing Wonders Connect!"
            ]
        }

        for message in demos.get(name, []):
            self.add_bubble(message, incoming=True)

        self.ids.screens.current = "chat"

    def go_home(self):
        self.ids.screens.current = "chats"

    def send_message(self):
        chat_screen = self.ids.screens.get_screen("chat")
        field = chat_screen.ids.message_input

        message = field.text.strip()

        if not message:
            return

        self.add_bubble(message, incoming=False)
        field.text = ""

    def add_bubble(self, message, incoming=True):
        app = App.get_running_app()

        if incoming:
            bubble_color = app.card_color
            anchor = "left"
        else:
            bubble_color = app.accent_color
            anchor = "right"

        bubble = MessageBubble(message, bubble_color)

        wrapper = AnchorLayout(
            anchor_x=anchor,
            size_hint_y=None,
            height=bubble.height + dp(8)
        )

        bubble.bind(
            height=lambda obj, value:
            setattr(wrapper, "height", value + dp(8))
        )

        wrapper.add_widget(bubble)

        chat_screen = self.ids.screens.get_screen("chat")
        chat_screen.ids.message_list.add_widget(wrapper)


class WondersConnectApp(App):
    dark_mode = BooleanProperty(True)

    bg_color = ListProperty([0.055, 0.09, 0.14, 1])
    panel_color = ListProperty([0.08, 0.13, 0.19, 1])
    card_color = ListProperty([0.11, 0.17, 0.23, 1])
    text_color = ListProperty([0.94, 0.97, 1, 1])
    muted_color = ListProperty([0.62, 0.70, 0.78, 1])
    accent_color = ListProperty([0.08, 0.65, 0.46, 1])

    def build(self):
        self.title = "Wonders Connect"
        Window.clearcolor = self.bg_color

        Builder.load_string(KV)
        self.apply_theme()

        return RootWidget()

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        self.apply_theme()

    def apply_theme(self):
        if self.dark_mode:
            self.bg_color = [0.055, 0.09, 0.14, 1]
            self.panel_color = [0.08, 0.13, 0.19, 1]
            self.card_color = [0.11, 0.17, 0.23, 1]
            self.text_color = [0.94, 0.97, 1, 1]
            self.muted_color = [0.62, 0.70, 0.78, 1]
        else:
            self.bg_color = [0.94, 0.96, 0.98, 1]
            self.panel_color = [1, 1, 1, 1]
            self.card_color = [1, 1, 1, 1]
            self.text_color = [0.10, 0.14, 0.19, 1]
            self.muted_color = [0.38, 0.44, 0.50, 1]

        Window.clearcolor = self.bg_color


if __name__ == "__main__":
    WondersConnectApp().run()
