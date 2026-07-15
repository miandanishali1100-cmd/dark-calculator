from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.core.window import Window

# Agar aap isko computer par test kar rahe hain, to mobile screen jaisa size dene ke liye:
# Window.size = (400, 650)

class AndroidCalculator(App):
    def build(self):
        self.expression = ""
        self.new_calc = False # Nayi calculation check karne ke liye

        # Main Layout (Vertical layout for mobile screens)
        main_layout = BoxLayout(orientation="vertical", spacing=10, padding=15)
        Window.clearcolor = (0.1, 0.1, 0.12, 1) # Dark Background color

        # ================= DISPLAY SCREEN =================
        self.display = TextInput(
            text="0",
            multiline=False, 
            readonly=True, 
            halign="right", 
            font_size=45,
            background_color=(0.15, 0.15, 0.18, 1), 
            foreground_color=(1, 1, 1, 1),
            size_hint=(1, 0.18),
            background_normal='',
            padding=[10, 20, 10, 10]
        )
        main_layout.add_widget(self.display)

        # ================= HISTORY PANEL (Scrollable) =================
        history_container = BoxLayout(orientation="vertical", size_hint=(1, 0.22), spacing=5)
        
        # History Title
        history_title = Label(
            text="Calculations History", 
            font_size=16, 
            size_hint=(1, 0.25), 
            color=(0, 0.7, 0.75, 1),
            halign="left"
        )
        history_title.bind(size=history_title.setter('text_size'))
        history_container.add_widget(history_title)

        # Scroll View
        self.scroll_view = ScrollView(size_hint=(1, 0.55))
        self.history_list = BoxLayout(orientation="vertical", size_hint_y=None, spacing=3)
        self.history_list.bind(minimum_height=self.history_list.setter('height'))
        self.scroll_view.add_widget(self.history_list)
        history_container.add_widget(self.scroll_view)

        # Clear History Button
        clear_hist_btn = Button(
            text="🗑 Clear History", 
            font_size=12, 
            size_hint=(1, 0.2),
            background_color=(0.9, 0.2, 0.3, 1), 
            color=(1, 1, 1, 1),
            background_normal=''
        )
        clear_hist_btn.bind(on_press=self.clear_history)
        history_container.add_widget(clear_hist_btn)

        main_layout.add_widget(history_container)

        # ================= KEYPAD BUTTONS =================
        buttons_layout = GridLayout(cols=4, spacing=8, size_hint=(1, 0.6))
        
        buttons = [
            'C', '/', '*', '-',
            '7', '8', '9', '+',
            '4', '5', '6', '=',
            '1', '2', '3', '0',
            '.'
        ]

        for text in buttons:
            # Theme Colors for Buttons
            if text in ['C', '/', '*', '-', '+']:
                bg_color = (0.2, 0.22, 0.25, 1)  # Darker grey for operators
                fg_color = (0, 0.7, 0.75, 1)      # Cyan text
            elif text == '=':
                bg_color = (0, 0.7, 0.75, 1)     # Accent Cyan background
                fg_color = (1, 1, 1, 1)          # White text
            else:
                bg_color = (0.15, 0.15, 0.18, 1) # Very dark grey for numbers
                fg_color = (1, 1, 1, 1)          # White text

            # Create Button with Rounded corner effect using border
            btn = Button(
                text=text, 
                font_size=24, 
                background_color=bg_color, 
                color=fg_color,
                background_normal='',
            )
            btn.bind(on_press=self.on_button_press)
            buttons_layout.add_widget(btn)

        main_layout.add_widget(buttons_layout)

        return main_layout

    def on_button_press(self, instance):
        text = instance.text

        # Agar pichli calculation complete ho chuki hai aur user naya digit dabata hai
        if self.new_calc and text not in ['+', '-', '*', '/']:
            self.expression = ""
            self.new_calc = False

        if text == 'C':
            self.expression = ""
            self.display.text = "0"
            self.new_calc = False
        elif text == '=':
            if self.expression:
                try:
                    result = str(eval(self.expression))
                    
                    # History box mein item add karein
                    history_text = f"{self.expression} = {result}"
                    history_item = Label(
                        text=history_text, 
                        font_size=14, 
                        size_hint_y=None, 
                        height=25, 
                        color=(0.8, 0.8, 0.8, 1),
                        halign="right"
                    )
                    history_item.bind(size=history_item.setter('text_size'))
                    self.history_list.add_widget(history_item)
                    
                    # Auto scroll to bottom
                    self.scroll_view.scroll_y = 0

                    self.display.text = result
                    self.expression = result
                    self.new_calc = True
                except Exception:
                    self.display.text = "Error"
                    self.expression = ""
                    self.new_calc = False
        else:
            self.new_calc = False
            # Zero check for starting
            if self.display.text == "0" and text not in ['+', '-', '*', '/']:
                self.expression = text
            else:
                self.expression += text
                
            self.display.text = self.expression

    def clear_history(self, instance):
        self.history_list.clear_widgets()

if __name__ == "__main__":
    AndroidCalculator().run()