from manim import *  # type: ignore


class Stroke(Scene):
    def construct(self):
        plane = NumberPlane(
            x_range=[0, 8, 1],
            y_range=[0, 3.5, 1],
            x_length=7,
            y_length=4,
            background_line_style={
                "stroke_color": GREY_B,
                "stroke_opacity": 0.35,
                "stroke_width": 1,
            },
            axis_config={"color": WHITE, "stroke_width": 2},
            faded_line_ratio=2,
        )
        axes = plane
        plane.to_edge(LEFT, buff=0.7).shift(DOWN * 0.2)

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
        dot = Dot(color=RED, radius=0.09)
        dot.add_updater(
            lambda m: m.move_to(stroke.point_from_proportion(alpha.get_value()))
        )
        dot.move_to(stroke.point_from_proportion(0))

        def get_point_components(alpha_value: float) -> tuple[float, float]:
            x_value, y_value = axes.p2c(stroke.point_from_proportion(alpha_value))[:2]
            return float(x_value), float(y_value)

        def format_point_from_alpha(alpha_value: float) -> str:
            x_value, y_value = get_point_components(alpha_value)
            return f"[{x_value:.2f}, {y_value:.2f}]"

        def get_current_coordinate_snapshot() -> Text:
            snapshot = Text(
                format_point_from_alpha(alpha.get_value()),
                font_size=24,
                color=BLUE,
            )
            snapshot.next_to(dot, DOWN, buff=0.35)
            return snapshot

        current_coordinate = always_redraw(
            lambda: Text(
                format_point_from_alpha(alpha.get_value()),
                font_size=24,
                color=BLUE,
            ).next_to(dot, DOWN, buff=0.35)
        )

        x_projection = always_redraw(
            lambda: DashedLine(
                axes.c2p(get_point_components(alpha.get_value())[0], 0),
                dot.get_center(),
                dash_length=0.08,
                color=GREEN,
                stroke_width=2,
            )
        )
        y_projection = always_redraw(
            lambda: DashedLine(
                axes.c2p(0, get_point_components(alpha.get_value())[1]),
                dot.get_center(),
                dash_length=0.08,
                color=ORANGE,
                stroke_width=2,
            )
        )

        x_axis_value = always_redraw(
            lambda: DecimalNumber(
                get_point_components(alpha.get_value())[0],
                num_decimal_places=2,
                color=GREEN,
                font_size=24,
            ).next_to(
                axes.c2p(get_point_components(alpha.get_value())[0], 0),
                DOWN,
                buff=0.2,
            )
        )
        y_axis_value = always_redraw(
            lambda: DecimalNumber(
                get_point_components(alpha.get_value())[1],
                num_decimal_places=2,
                color=ORANGE,
                font_size=24,
            ).next_to(
                axes.c2p(0, get_point_components(alpha.get_value())[1]),
                LEFT,
                buff=0.2,
            )
        )

        log_title = Text("Coordinates", font_size=28, color=YELLOW)
        log_title.to_corner(UR, buff=0.6)

        log_entries = VGroup()

        def place_log_entries() -> None:
            if len(log_entries) == 0:
                return
            log_entries.arrange(DOWN, buff=0.15)
            log_entries.next_to(log_title, DOWN, buff=0.25)

        def add_coordinate_entry(alpha_value: float) -> None:
            label = format_point_from_alpha(alpha_value)
            print(label)
            entry = Text(label, font_size=22, color=BLUE)
            log_entries.add(entry)
            place_log_entries()
            source = get_current_coordinate_snapshot()
            self.add(source)
            self.play(TransformFromCopy(source, entry), run_time=0.3)
            self.remove(source)

        self.play(Create(plane), Write(x_label), Write(y_label), run_time=1.8)
        self.play(Create(stroke), run_time=1)
        self.play(Write(intro_text), run_time=0.8)
        self.wait(2)
        self.play(FadeOut(intro_text), run_time=0.5)

        self.play(
            FadeIn(dot),
            FadeIn(current_coordinate),
            Create(x_projection),
            Create(y_projection),
            FadeIn(x_axis_value),
            FadeIn(y_axis_value),
            run_time=0.5,
        )

        # First pass: continuous motion along the curve.
        self.play(alpha.animate.set_value(1), run_time=4, rate_func=smooth)
        self.wait(0.5)

        # Second pass: sample, log, move, then pause before the next sample.
        self.play(
            alpha.animate.set_value(0),
            FadeIn(log_title),
            run_time=0.75,
            rate_func=smooth,
        )

        dt = 0.4
        t = 0.5
        step = 0.08

        while alpha.get_value() < 1:
            current_alpha = alpha.get_value()
            add_coordinate_entry(current_alpha)

            next_alpha = min(current_alpha + step, 1)
            self.play(
                alpha.animate.set_value(next_alpha),
                run_time=dt,
                rate_func=smooth,
            )

            if next_alpha < 1:
                self.wait(t)
                t = max(0.01, t - 0.05)

        add_coordinate_entry(1)
        self.wait(1)
