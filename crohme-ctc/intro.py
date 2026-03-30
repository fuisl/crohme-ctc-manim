from manim import *  # type: ignore


class HandWritingRaw(Scene):
    def construct(self):
        svg = SVGMobject("./assets/handwriting.svg", height=5, fill_color=WHITE)
        self.play(Write(svg, reverse=True, remover=False), run_time=2)

        self.wait(2)

        # move to the left
        self.play(svg.animate.shift(LEFT * 3), run_time=1)

        # draw arrow to the right
        arrow = Arrow(start=LEFT, end=RIGHT, color=WHITE, stroke_width=5)
        self.play(Write(arrow), run_time=0.5)

        # latex math formular e^i/pi + 1 = 0 to the right of the arrow
        expr = MathTex(r"e^{i\pi} + 1 = 0", font_size=48)
        expr.next_to(arrow, RIGHT, buff=1)
        self.play(Write(expr), run_time=1)

        self.play(Indicate(expr), run_time=1)

        # add LaTeX logo text above the expression
        text = Tex(r"\LaTeX", font_size=36, color=BLUE)
        text.next_to(expr, UP, buff=0.5)
        self.play(Write(text), run_time=1)

        self.wait(2)

        # add a question mark above the arrow
        question_mark = Text("?", font_size=48, color=WHITE)
        question_mark.next_to(arrow, UP, buff=0.2)
        self.play(Write(question_mark), run_time=1)
        self.wait(2)

class IntroTitle(Scene):
    def construct(self):
        title = Text("Handwriting Temporal Classification", font_size=48)
        self.play(Write(title), run_time=2)
        self.wait(2)
