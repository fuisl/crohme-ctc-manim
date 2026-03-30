from manim import *  # type: ignore


class Stroke(Scene):
    def construct(self):
        axes = Axes(
            x_range=[0, 8, 1],
            y_range=[0, 3.5, 1],
            x_length=7,
            y_length=4,
            axis_config={"color": WHITE},
            tips=False,
        )
        axes.to_edge(LEFT, buff=0.7).shift(DOWN * 0.2)

        x_label = axes.get_x_axis_label("x")
        y_label = axes.get_y_axis_label("y")

        stroke_points = [
            (0.5, 2.2),
            (1.4, 1.7),
            (2.4, 2.0),
            (3.3, 2.2),
            (4.3, 1.7),
            (5.4, 1.4),
            (6.5, 2.2),
        ]

        stroke = VMobject(color=WHITE, stroke_width=5)
        stroke.set_points_smoothly([axes.c2p(x, y) for x, y in stroke_points])

        intro_text = Text("This is a stroke", font_size=32, color=WHITE)
        intro_text.next_to(stroke, UP, buff=0.5)

        alpha = ValueTracker(0)
        dot = Dot(color=RED)
        dot.add_updater(
            lambda m: m.move_to(stroke.point_from_proportion(alpha.get_value()))
        )
        dot.move_to(stroke.point_from_proportion(0))

        def format_point_from_alpha(alpha_value: float) -> str:
            x_value, y_value = axes.p2c(stroke.point_from_proportion(alpha_value))[:2]
            return f"[{x_value:.2f}, {y_value:.2f}]"

        current_coordinate = always_redraw(
            lambda: Text(
                format_point_from_alpha(alpha.get_value()),
                font_size=24,
                color=BLUE,
            ).next_to(dot, DOWN, buff=0.35)
        )

        log_title = Text("Coordinates", font_size=28, color=YELLOW)
        log_title.to_corner(UR, buff=0.6)

        log_entries = VGroup()

        def place_log_entries() -> None:
            if len(log_entries) == 0:
                return
            log_entries.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            log_entries.next_to(log_title, DOWN, aligned_edge=LEFT, buff=0.25)

        def add_coordinate_entry(alpha_value: float) -> None:
            label = format_point_from_alpha(alpha_value)
            print(label)
            entry = Text(label, font_size=22, color=BLUE)
            log_entries.add(entry)
            place_log_entries()
            self.play(FadeIn(entry, shift=RIGHT * 0.15), run_time=0.2)

        self.play(Create(axes), Write(x_label), Write(y_label), run_time=1.8)
        self.play(Create(stroke), run_time=1)
        self.play(Write(intro_text), run_time=0.8)
        self.play(FadeOut(intro_text), run_time=0.5)

        self.play(FadeIn(dot), FadeIn(current_coordinate), run_time=0.4)

        # First pass: continuous motion along the curve.
        self.play(alpha.animate.set_value(1), run_time=3.5, rate_func=linear)
        self.wait(0.5)

        # Second pass: sample, log, move, then pause before the next sample.
        self.play(
            alpha.animate.set_value(0),
            FadeOut(current_coordinate),
            FadeIn(log_title),
            run_time=0.5,
        )

        dt = 0.4
        t = 0.7
        step = 0.08

        while alpha.get_value() < 1:
            current_alpha = alpha.get_value()
            add_coordinate_entry(current_alpha)

            next_alpha = min(current_alpha + step, 1)
            self.play(
                alpha.animate.set_value(next_alpha),
                run_time=dt,
                rate_func=linear,
            )

            if next_alpha < 1:
                self.wait(t)

        add_coordinate_entry(1)
        self.wait(1)
