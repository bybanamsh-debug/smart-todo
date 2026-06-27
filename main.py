from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label

class TodoApp(App):
    def build(self):
        self.title = "Smart To-Do List"
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        title_label = Label(text="My Daily Tasks ✨", font_size=24, size_hint_y=None, height=50)
        main_layout.add_widget(title_label)
        
        self.task_input = TextInput(hint_text="Write a new task here...", multiline=False, size_hint_y=None, height=50)
        main_layout.add_widget(self.task_input)
        
        add_btn = Button(text="Add Task (+)", size_hint_y=None, height=50, background_color=(0.2, 0.6, 1, 1))
        add_btn.bind(on_press=self.add_task)
        main_layout.add_widget(add_btn)
        
        self.scroll = ScrollView()
        self.task_list_layout = BoxLayout(orientation='vertical', spacing=10, size_hint_y=None)
        self.task_list_layout.bind(minimum_height=self.task_list_layout.setter('height'))
        self.scroll.add_widget(self.task_list_layout)
        
        main_layout.add_widget(self.scroll)
        return main_layout

    def add_task(self, instance):
        task_text = self.task_input.text.strip()
        if task_text:
            task_box = BoxLayout(orientation='horizontal', size_hint_y=None, height=40)
            task_label = Label(text=task_text, halign='left')
            del_btn = Button(text="X", size_hint_x=None, width=40, background_color=(1, 0.3, 0.3, 1))
            del_btn.bind(on_press=lambda btn: self.delete_task(task_box))
            task_box.add_widget(task_label)
            task_box.add_widget(del_btn)
            self.task_list_layout.add_widget(task_box)
            self.task_input.text = ""

    def delete_task(self, task_box):
        self.task_list_layout.remove_widget(task_box)

if __name__ == '__main__':
    TodoApp().run()
