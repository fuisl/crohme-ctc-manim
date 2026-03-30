from manim import *  # type: ignore


def get_curvy_x_strokes() -> tuple[list[tuple[float, float]], list[tuple[float, float]]]:
    stroke_a_points = [
        (1.20, 2.55),
        (1.45, 2.75),
        (1.80, 2.60),
        (2.10, 2.20),
        (2.35, 1.85),
        (2.70, 1.40),
        (3.10, 1.10),
        (3.55, 0.98),
    ]
    stroke_b_points = [
        (1.25, 1.00),
        (1.68, 0.92),
        (2.05, 1.05),
        (2.35, 1.38),
        (2.58, 1.80),
        (2.85, 2.25),
        (3.22, 2.58),
        (3.55, 2.70),
    ]
    return stroke_a_points, stroke_b_points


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
        self.play(
            FadeOut(dot),
            FadeOut(current_coordinate),
            FadeOut(x_projection),
            FadeOut(y_projection),
            FadeOut(x_axis_value),
            FadeOut(y_axis_value),
            FadeOut(log_title),
            FadeOut(log_entries),
            run_time=0.5,
        )

        stroke_a_points, stroke_b_points = get_curvy_x_strokes()
        stroke_a = VMobject(color=WHITE, stroke_width=5)
        stroke_a.set_points_smoothly([axes.c2p(x, y) for x, y in stroke_a_points])

        stroke_b = VMobject(color=WHITE, stroke_width=5)
        stroke_b.set_points_smoothly([axes.c2p(x, y) for x, y in stroke_b_points])

        self.play(
            ReplacementTransform(stroke.copy(), stroke_a),
            ReplacementTransform(stroke, stroke_b),
            run_time=1.2,
            rate_func=smooth,
        )
        self.wait(1)


class StrokeToX(Scene):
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

        source_stroke_points = [
            (1.10, 2.15),
            (1.55, 1.95),
            (2.00, 1.75),
            (2.50, 1.90),
            (2.95, 2.05),
            (3.45, 1.70),
            (3.90, 1.35),
        ]
        stroke_a_points, stroke_b_points = get_curvy_x_strokes()

        source_stroke = VMobject(color=WHITE, stroke_width=5)
        source_stroke.set_points_smoothly(
            [axes.c2p(x, y) for x, y in source_stroke_points]
        )

        stroke_a = VMobject(color=WHITE, stroke_width=5)
        stroke_a.set_points_smoothly([axes.c2p(x, y) for x, y in stroke_a_points])

        stroke_b = VMobject(color=WHITE, stroke_width=5)
        stroke_b.set_points_smoothly([axes.c2p(x, y) for x, y in stroke_b_points])

        morph_text = Text("One stroke becomes handwritten x", font_size=30, color=WHITE)
        morph_text.next_to(source_stroke, UP, buff=0.5)

        progress = ValueTracker(0)

        dot_a = Dot(color=RED, radius=0.09)
        dot_b = Dot(color=TEAL, radius=0.09)
        dot_a.add_updater(
            lambda m: m.move_to(stroke_a.point_from_proportion(progress.get_value()))
        )
        dot_b.add_updater(
            lambda m: m.move_to(stroke_b.point_from_proportion(progress.get_value()))
        )
        dot_a.move_to(stroke_a.point_from_proportion(0))
        dot_b.move_to(stroke_b.point_from_proportion(0))

        def get_path_components(path: VMobject, alpha_value: float) -> tuple[float, float]:
            x_value, y_value = axes.p2c(path.point_from_proportion(alpha_value))[:2]
            return float(x_value), float(y_value)

        def format_path_coordinate(path: VMobject, alpha_value: float) -> str:
            x_value, y_value = get_path_components(path, alpha_value)
            return f"[{x_value:.2f}, {y_value:.2f}]"

        live_label_a = always_redraw(
            lambda: Text(
                format_path_coordinate(stroke_a, progress.get_value()),
                font_size=20,
                color=RED,
            ).next_to(dot_a, UL, buff=0.2)
        )
        live_label_b = always_redraw(
            lambda: Text(
                format_path_coordinate(stroke_b, progress.get_value()),
                font_size=20,
                color=TEAL,
            ).next_to(dot_b, DR, buff=0.2)
        )

        panel_a = RoundedRectangle(
            width=2.2,
            height=5.1,
            corner_radius=0.14,
            stroke_color=RED,
            stroke_width=2,
        )
        panel_b = RoundedRectangle(
            width=2.2,
            height=5.1,
            corner_radius=0.14,
            stroke_color=TEAL,
            stroke_width=2,
        )
        panel_b.to_edge(RIGHT, buff=0.25).shift(DOWN * 0.15)
        panel_a.next_to(panel_b, LEFT, buff=0.18)

        list_title_a = Text("Stroke 1", font_size=22, color=RED)
        list_title_a.move_to(panel_a.get_top() + DOWN * 0.28)
        list_title_b = Text("Stroke 2", font_size=22, color=TEAL)
        list_title_b.move_to(panel_b.get_top() + DOWN * 0.28)

        entries_a = VGroup()
        entries_b = VGroup()

        def place_entries(entries: VGroup, title: Text, panel: RoundedRectangle) -> None:
            if len(entries) == 0:
                return
            entries.arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            entries.next_to(title, DOWN, aligned_edge=LEFT, buff=0.14)
            entries.align_to(panel, LEFT).shift(RIGHT * 0.18)

        def get_snapshot(path: VMobject, dot: Dot, color: ManimColor, side: Vector) -> Text:
            snapshot = Text(
                format_path_coordinate(path, progress.get_value()),
                font_size=20,
                color=color,
            )
            snapshot.next_to(dot, side, buff=0.2)
            return snapshot

        def prepare_entries() -> tuple[Text, Text, Text, Text]:
            entry_a = Text(
                format_path_coordinate(stroke_a, progress.get_value()),
                font_size=16,
                color=RED,
            )
            entry_b = Text(
                format_path_coordinate(stroke_b, progress.get_value()),
                font_size=16,
                color=TEAL,
            )
            entries_a.add(entry_a)
            entries_b.add(entry_b)
            place_entries(entries_a, list_title_a, panel_a)
            place_entries(entries_b, list_title_b, panel_b)
            source_a = get_snapshot(stroke_a, dot_a, RED, UL)
            source_b = get_snapshot(stroke_b, dot_b, TEAL, DR)
            print(f"stroke_1 {entry_a.text}")
            print(f"stroke_2 {entry_b.text}")
            return entry_a, entry_b, source_a, source_b

        self.play(Create(plane), Write(x_label), Write(y_label), run_time=1.6)
        self.play(Create(source_stroke), run_time=1)
        # self.play(Write(morph_text), run_time=0.7)
        # self.play(FadeOut(morph_text), run_time=0.35)
        self.play(
            ReplacementTransform(source_stroke.copy(), stroke_a),
            ReplacementTransform(source_stroke, stroke_b),
            run_time=1.2,
            rate_func=smooth,
        )

        self.play(
            FadeIn(dot_a),
            FadeIn(dot_b),
            FadeIn(live_label_a),
            FadeIn(live_label_b),
            FadeIn(panel_a),
            FadeIn(panel_b),
            FadeIn(list_title_a),
            FadeIn(list_title_b),
            run_time=0.4,
        )

        dt = 0.28
        step = 0.08

        while progress.get_value() < 1:
            entry_a, entry_b, source_a, source_b = prepare_entries()
            self.add(source_a, source_b)

            next_progress = min(progress.get_value() + step, 1)
            self.play(
                progress.animate.set_value(next_progress),
                TransformFromCopy(source_a, entry_a),
                TransformFromCopy(source_b, entry_b),
                run_time=dt,
                rate_func=smooth,
            )
            self.remove(source_a, source_b)

        entry_a, entry_b, source_a, source_b = prepare_entries()
        self.add(source_a, source_b)
        self.play(
            TransformFromCopy(source_a, entry_a),
            TransformFromCopy(source_b, entry_b),
            run_time=0.25,
        )
        self.remove(source_a, source_b)
        self.wait(1)


class SparseXReconstruction(Scene):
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

        stroke_a_points, stroke_b_points = get_curvy_x_strokes()

        smooth_a = VMobject(color=GREY_A, stroke_width=5)
        smooth_a.set_points_smoothly([axes.c2p(x, y) for x, y in stroke_a_points])

        smooth_b = VMobject(color=GREY_A, stroke_width=5)
        smooth_b.set_points_smoothly([axes.c2p(x, y) for x, y in stroke_b_points])

        title = Text("Sparse samples still reconstruct x", font_size=30, color=WHITE)
        title.to_edge(UP, buff=0.35)

        sample_alphas = [i / 5 for i in range(6)]
        sampled_points_a = [
            smooth_a.point_from_proportion(alpha_value) for alpha_value in sample_alphas
        ]
        sampled_points_b = [
            smooth_b.point_from_proportion(alpha_value) for alpha_value in sample_alphas
        ]

        sample_dots_a = VGroup(
            *[Dot(point, color=RED, radius=0.06) for point in sampled_points_a]
        )
        sample_dots_b = VGroup(
            *[Dot(point, color=TEAL, radius=0.06) for point in sampled_points_b]
        )

        dot_a = Dot(color=RED, radius=0.09).move_to(sampled_points_a[0])
        dot_b = Dot(color=TEAL, radius=0.09).move_to(sampled_points_b[0])

        sparse_label = Text("Sparse coordinate samples", font_size=24, color=YELLOW)
        sparse_label.to_edge(RIGHT, buff=0.45).shift(UP * 2.2)

        reconstruction_label = Text(
            "Straight-line reconstruction",
            font_size=24,
            color=YELLOW,
        )
        reconstruction_label.to_edge(RIGHT, buff=0.45).shift(DOWN * 0.2)

        polyline_a = VMobject(color=RED, stroke_width=6)
        polyline_a.set_points_as_corners(sampled_points_a)
        polyline_b = VMobject(color=TEAL, stroke_width=6)
        polyline_b.set_points_as_corners(sampled_points_b)

        self.play(Create(plane), Write(x_label), Write(y_label), run_time=1.6)
        self.play(Write(title), run_time=0.8)
        self.play(Create(smooth_a), Create(smooth_b), run_time=1)
        self.play(FadeIn(dot_a), FadeIn(dot_b), FadeIn(sparse_label), run_time=0.3)

        for index in range(len(sample_alphas)):
            self.play(
                FadeIn(sample_dots_a[index], scale=0.6),
                FadeIn(sample_dots_b[index], scale=0.6),
                run_time=0.08,
            )

            if index < len(sample_alphas) - 1:
                self.play(
                    dot_a.animate.move_to(sampled_points_a[index + 1]),
                    dot_b.animate.move_to(sampled_points_b[index + 1]),
                    run_time=0.35,
                    rate_func=smooth,
                )

        self.play(
            FadeIn(reconstruction_label),
            smooth_a.animate.set_stroke(opacity=0.35),
            smooth_b.animate.set_stroke(opacity=0.35),
            run_time=0.4,
        )
        self.play(Create(polyline_a), Create(polyline_b), run_time=1.1)
        self.wait(1)
