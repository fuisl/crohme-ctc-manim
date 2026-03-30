from manim import * # type: ignore

class HandWritingRaw(Scene):
    def construct(self):
        svg = SVGMobject("./assets/handwriting.svg", height=5, fill_color=WHITE)
        self.play(DrawBorderThenFill(svg), run_time=2)

        # move to the left
        self.play(svg.animate.shift(LEFT * 3), run_time=1)

        # draw arrow to the right
        arrow = Arrow(start=LEFT, end=RIGHT, color=WHITE)
        self.play(Create(arrow), run_time=1)

        # latex math formular e^i/pi + 1 = 0 to the right of the arrow
        expr = MathTex(r"e^{i\pi} + 1 = 0", font_size=48)
        expr.next_to(arrow, RIGHT, buff=0.5)
        self.play(Write(expr), run_time=1)

class IntroTitle(Scene):
    def construct(self):
        title = Text("Handwriting Temporal Classification", font_size=48)
        self.play(Write(title), run_time=2)
        self.wait(2)