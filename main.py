import os
from datetime import datetime
from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.screenmanager import ScreenManager, Screen
from database import Database

KV = r"""
#:import dp kivy.metrics.dp
<DarkButton@Button>:
    background_normal: ''
    background_color: 0.10, 0.78, 0.48, 1
    color: 0.03, 0.06, 0.05, 1
    bold: True
    size_hint_y: None
    height: dp(48)

<DarkInput@TextInput>:
    background_normal: ''
    background_active: ''
    background_color: 0.10, 0.12, 0.15, 1
    foreground_color: 0.94, 0.96, 0.97, 1
    hint_text_color: 0.55, 0.60, 0.65, 1
    cursor_color: 0.10, 0.85, 0.52, 1
    padding: dp(12), dp(12)
    size_hint_y: None
    height: dp(48)
    multiline: False

<RootScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: dp(18)
        spacing: dp(12)
        canvas.before:
            Color:
                rgba: 0.035, 0.045, 0.06, 1
            Rectangle:
                pos: self.pos
                size: self.size
        Label:
            text: '[b]SAMAN HUB[/b]'
            markup: True
            font_size: '27sp'
            color: 0.10, 0.88, 0.55, 1
            size_hint_y: None
            height: dp(55)
        Label:
            text: 'Shaxsiy ish boshqaruv markazi'
            color: 0.65, 0.70, 0.75, 1
            size_hint_y: None
            height: dp(25)
        Label:
            text: root.status
            color: 0.95, 0.96, 0.97, 1
            size_hint_y: None
            height: dp(35)
        DarkButton:
            text: 'BUSINESS — SAVDO'
            on_release: app.root.current = 'sales'
        DarkButton:
            text: 'SAVDO TARIXI'
            on_release: app.root.current = 'history'
        DarkButton:
            text: 'FOYDALANUVCHILAR'
            on_release: app.root.current = 'users'
        Widget:
            size_hint_y: 1
        Label:
            text: 'Core 0.1  •  Offline First'
            color: 0.40, 0.46, 0.52, 1
            size_hint_y: None
            height: dp(25)

<SalesScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: dp(16)
        spacing: dp(10)
        canvas.before:
            Color:
                rgba: 0.035, 0.045, 0.06, 1
            Rectangle:
                pos: self.pos
                size: self.size
        Label:
            text: '[b]YANGI SAVDO[/b]'
            markup: True
            font_size: '22sp'
            color: 0.10, 0.88, 0.55, 1
            size_hint_y: None
            height: dp(45)
        DarkInput:
            id: product
            hint_text: 'Mahsulot nomi'
        DarkInput:
            id: amount
            hint_text: 'Jami summa (so‘m)'
            input_filter: 'int'
        Label:
            text: 'To‘lov taqsimoti (jami summaga teng bo‘lishi shart)'
            color: 0.75, 0.80, 0.84, 1
            size_hint_y: None
            height: dp(30)
        DarkInput:
            id: cash
            hint_text: 'Naqd'
            input_filter: 'int'
        DarkInput:
            id: card
            hint_text: 'Karta'
            input_filter: 'int'
        DarkInput:
            id: plastic
            hint_text: 'Plastik / terminal'
            input_filter: 'int'
        DarkInput:
            id: note
            hint_text: 'Izoh (ixtiyoriy)'
        Label:
            id: message
            text: ''
            color: 1, 0.65, 0.25, 1
            size_hint_y: None
            height: dp(35)
        DarkButton:
            text: 'TEKSHIRISH VA TASDIQLASH'
            on_release: root.review_sale()
        Button:
            text: 'ORTGA'
            size_hint_y: None
            height: dp(42)
            on_release: app.root.current = 'home'

<HistoryScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: dp(16)
        spacing: dp(8)
        canvas.before:
            Color:
                rgba: 0.035, 0.045, 0.06, 1
            Rectangle:
                pos: self.pos
                size: self.size
        Label:
            text: '[b]SAVDO TARIXI[/b]'
            markup: True
            color: 0.10, 0.88, 0.55, 1
            font_size: '22sp'
            size_hint_y: None
            height: dp(45)
        ScrollView:
            Label:
                id: rows
                text: root.history_text
                markup: True
                color: 0.92, 0.94, 0.96, 1
                text_size: self.width, None
                size_hint_y: None
                height: self.texture_size[1] + dp(20)
                valign: 'top'
        DarkButton:
            text: 'YANGILASH'
            on_release: root.refresh()
        Button:
            text: 'ORTGA'
            size_hint_y: None
            height: dp(42)
            on_release: app.root.current = 'home'

<UsersScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: dp(16)
        spacing: dp(8)
        canvas.before:
            Color:
                rgba: 0.035, 0.045, 0.06, 1
            Rectangle:
                pos: self.pos
                size: self.size
        Label:
            text: '[b]FOYDALANUVCHILAR[/b]'
            markup: True
            color: 0.10, 0.88, 0.55, 1
            font_size: '22sp'
            size_hint_y: None
            height: dp(45)
        Label:
            id: user_rows
            text: root.users_text
            color: 0.92, 0.94, 0.96, 1
            text_size: self.width, None
            size_hint_y: None
            height: self.texture_size[1] + dp(20)
        Label:
            text: 'Demo versiyada foydalanuvchi qo‘shish admin paneli hali ulanmagan.'
            color: 0.65, 0.70, 0.75, 1
        Button:
            text: 'ORTGA'
            size_hint_y: None
            height: dp(42)
            on_release: app.root.current = 'home'
"""

class RootScreen(Screen):
    status = StringProperty("Xush kelibsiz!")

class SalesScreen(Screen):
    def review_sale(self):
        app = App.get_running_app()
        p = self.ids.product.text.strip()
        try:
            total = int(self.ids.amount.text)
            cash = int(self.ids.cash.text or 0)
            card = int(self.ids.card.text or 0)
            plastic = int(self.ids.plastic.text or 0)
        except ValueError:
            self.ids.message.text = "Summalarni raqam bilan kiriting."
            return
        if not p or total <= 0:
            self.ids.message.text = "Mahsulot nomi va to‘g‘ri summa kiriting."
            return
        if cash + card + plastic != total:
            self.ids.message.text = "To‘lovlar yig‘indisi jami summaga teng emas."
            return
        from kivy.uix.popup import Popup
        from kivy.uix.boxlayout import BoxLayout
        from kivy.uix.label import Label
        from kivy.uix.button import Button
        box = BoxLayout(orientation="vertical", padding=12, spacing=10)
        box.add_widget(Label(text=f"{p}\\nJami: {total:,} so‘m\\nNaqd: {cash:,}\\nKarta: {card:,}\\nPlastik: {plastic:,}\\n\\nSavdoni tasdiqlaysizmi?"))
        buttons = BoxLayout(size_hint_y=None, height="48dp", spacing=8)
        popup = Popup(title="Savdoni tasdiqlash", content=box, size_hint=(.9, .55))
        cancel = Button(text="Bekor qilish")
        yes = Button(text="Tasdiqlash", background_color=(.1,.78,.48,1))
        buttons.add_widget(cancel); buttons.add_widget(yes); box.add_widget(buttons)
        cancel.bind(on_release=popup.dismiss)
        def save(*_):
            app.db.add_sale(p, total, cash, card, plastic, self.ids.note.text, app.current_user_id)
            popup.dismiss()
            self.ids.message.text = "Savdo saqlandi."
            self.ids.product.text = self.ids.amount.text = ""
            self.ids.cash.text = self.ids.card.text = self.ids.plastic.text = self.ids.note.text = ""
        yes.bind(on_release=save)
        popup.open()

class HistoryScreen(Screen):
    history_text = StringProperty("Yuklanmoqda...")
    def on_pre_enter(self, *args):
        self.refresh()
    def refresh(self):
        app = App.get_running_app()
        rows = app.db.get_sales(app.current_role, app.current_user_id)
        if not rows:
            self.history_text = "Hozircha savdolar yo‘q."
            return
        out = []
        for r in rows:
            out.append(f"[b]{r['product']}[/b] — {r['total']:,} so‘m\\n{r['created_at']} • {r['seller']}\\nNaqd {r['cash']:,} | Karta {r['card']:,} | Plastik {r['plastic']:,}\\n")
        self.history_text = "\\n".join(out)

class UsersScreen(Screen):
    users_text = StringProperty("")
    def on_pre_enter(self, *args):
        app = App.get_running_app()
        self.users_text = "\\n".join([f"{u['username']} — {u['role']}" for u in app.db.get_users()])

class SamanHubApp(App):
    current_user_id = 1
    current_role = "owner"
    def build(self):
        self.title = "SAMAN HUB"
        data_dir = self.user_data_dir
        os.makedirs(data_dir, exist_ok=True)
        self.db = Database(os.path.join(data_dir, "saman_hub.db"))
        Builder.load_string(KV)
        sm = ScreenManager()
        sm.add_widget(RootScreen(name="home"))
        sm.add_widget(SalesScreen(name="sales"))
        sm.add_widget(HistoryScreen(name="history"))
        sm.add_widget(UsersScreen(name="users"))
        return sm

if __name__ == "__main__":
    SamanHubApp().run()
