# Wristwatch app (Kivy) - pip install kivy
import math
from datetime import datetime

from kivy.app import App
from kivy.clock import Clock
from kivy.core.text import Label as CoreLabel
from kivy.core.window import Window
from kivy.graphics import Color, Ellipse, Line, Rectangle, RoundedRectangle
from kivy.uix.widget import Widget


class Watch(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(pos=self.draw, size=self.draw)
        Clock.schedule_interval(self.draw, 1 / 30)

    def point(self, angle, length):
        """Angle in degrees, clockwise from 12 o'clock."""
        a = math.radians(angle)
        return (self.center_x + length * math.sin(a),
                self.center_y + length * math.cos(a))

    def circle(self, radius):
        Ellipse(pos=(self.center_x - radius, self.center_y - radius),
                size=(radius * 2, radius * 2))

    def text(self, value, x, y, size, color):
        label = CoreLabel(text=value, font_size=size, color=color)
        label.refresh()
        w, h = label.texture.size
        Color(1, 1, 1, 1)
        Rectangle(texture=label.texture, pos=(x - w / 2, y - h / 2), size=(w, h))

    def hand(self, angle, length, width, color):
        Color(*color)
        Line(points=[*self.point(angle + 180, length * 0.15),
                     *self.point(angle, length)], width=width, cap="round")

    def draw(self, *args):
        now = datetime.now()
        r = min(self.width, self.height) * 0.42
        cx, cy = self.center
        seconds = now.second + now.microsecond / 1e6
        minutes = now.minute + seconds / 60
        hours = now.hour % 12 + minutes / 60

        self.canvas.clear()
        with self.canvas:
            # strap
            Color(0.35, 0.2, 0.12, 1)
            for y in (cy + r * 0.8, cy - r * 2):
                RoundedRectangle(pos=(cx - r * 0.5, y), size=(r, r * 1.2), radius=[r * 0.15])
            # crown
            Color(0.75, 0.75, 0.78, 1)
            RoundedRectangle(pos=(cx + r * 1.02, cy - r * 0.12),
                             size=(r * 0.13, r * 0.24), radius=[r * 0.04])
            # case and dial
            self.circle(r * 1.08)
            Color(0.06, 0.13, 0.25, 1)
            self.circle(r)

            # ticks and numbers
            for i in range(60):
                big = i % 5 == 0
                Color(0.9, 0.9, 0.9, 1 if big else 0.45)
                Line(points=[*self.point(i * 6, r * (0.88 if big else 0.92)),
                             *self.point(i * 6, r * 0.96)],
                     width=r * (0.009 if big else 0.003))
            for n in range(1, 13):
                self.text(str(n), *self.point(n * 30, r * 0.75), r * 0.12, (1, 1, 1, 1))

            # date and digital time
            self.text(now.strftime("%d/%m/%Y"), cx, cy + r * 0.32, r * 0.09, (0.9, 0.75, 0.4, 1))
            self.text(now.strftime("%H:%M:%S"), cx, cy - r * 0.36, r * 0.12, (0.9, 0.75, 0.4, 1))

            self.hand(hours * 30, r * 0.5, r * 0.025, (1, 1, 1, 1))
            self.hand(minutes * 6, r * 0.72, r * 0.016, (1, 1, 1, 1))
            self.hand(seconds * 6, r * 0.86, r * 0.005, (0.95, 0.3, 0.2, 1))
            Color(0.95, 0.3, 0.2, 1)
            self.circle(r * 0.04)


class WatchApp(App):
    title = "Wristwatch"

    def build(self):
        Window.clearcolor = (0.93, 0.93, 0.91, 1)
        return Watch()


if __name__ == "__main__":
    WatchApp().run()
