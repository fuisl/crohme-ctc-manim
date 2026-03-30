import random

from manim import *


def get_curvy_x_strokes() -> (
    tuple[list[tuple[float, float]], list[tuple[float, float]]]
):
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


class MultipleXOnNumberPlane(Scene):
    def build_stroke(
        self,
        plane: NumberPlane,
        points: list[tuple[float, float]],
        color: ManimColor,
    ) -> VMobject:
        stroke = VMobject(color=color, stroke_width=5)
        stroke.set_points_smoothly([plane.c2p(x, y) for x, y in points])
        return stroke

    def construct(self):
        x_max = 16
        y_max = 9
        plane_width = config.frame_width - 0.4
        plane_height = plane_width * y_max / x_max

        plane = NumberPlane(
            x_range=[0, x_max, 1],
            y_range=[0, y_max, 1],
            x_length=plane_width,
            y_length=plane_height,
            background_line_style={
                "stroke_color": BLUE_D,
                "stroke_opacity": 0.45,
                "stroke_width": 1,
            },
            faded_line_ratio=2,
            axis_config={
                "color": BLUE_B,
                "stroke_width": 2,
            },
        )
        plane.center()

        stroke_a_points, stroke_b_points = get_curvy_x_strokes()
        stroke_a = self.build_stroke(plane, stroke_a_points, WHITE)
        stroke_b = self.build_stroke(plane, stroke_b_points, WHITE)

        sample_dots_a = VGroup(
            *[Dot(plane.c2p(x, y), radius=0.045, color=RED) for x, y in stroke_a_points]
        )
        sample_dots_b = VGroup(
            *[Dot(plane.c2p(x, y), radius=0.045, color=TEAL) for x, y in stroke_b_points]
        )

        def format_point(point: tuple[float, float]) -> list[str]:
            return [f"{point[0]:.2f}", f"{point[1]:.2f}"]

        def row_color(row_index: int) -> ManimColor:
            if row_index in (0, 1):
                return RED
            if row_index in (3, 4):
                return TEAL
            return WHITE

        delta_tracker = ValueTracker(0.0)

        matrix_rows = [
            format_point(stroke_a_points[0]),
            format_point(stroke_a_points[1]),
            [r"\vdots", r"\vdots"],
            format_point(stroke_b_points[0]),
            format_point(stroke_b_points[1]),
        ]

        def build_base_matrix() -> MobjectMatrix:
            entry_rows = [
                [
                    MathTex(entry, font_size=24, color=row_color(row_index))
                    for entry in row
                ]
                for row_index, row in enumerate(matrix_rows)
            ]
            matrix = MobjectMatrix(
                entry_rows,
                h_buff=0.8,
                v_buff=0.48,
                bracket_h_buff=0.15,
                bracket_v_buff=0.12,
            )
            matrix.scale(0.72)
            return matrix

        def build_delta_matrix() -> tuple[MobjectMatrix, list[list[DecimalNumber | None]]]:
            entry_rows: list[list[Mobject]] = []
            delta_entries: list[list[DecimalNumber | None]] = []
            for row_index, row in enumerate(matrix_rows):
                current_row: list[Mobject] = []
                current_delta_row: list[DecimalNumber | None] = []
                for _ in row:
                    if row_index == 2:
                        current_row.append(MathTex(r"\vdots", font_size=24, color=YELLOW))
                        current_delta_row.append(None)
                    else:
                        entry = DecimalNumber(
                            0.0,
                            num_decimal_places=2,
                            color=YELLOW,
                            font_size=24,
                            edge_to_fix=ORIGIN,
                        )
                        current_row.append(entry)
                        current_delta_row.append(entry)
                entry_rows.append(current_row)
                delta_entries.append(current_delta_row)

            matrix = MobjectMatrix(
                entry_rows,
                h_buff=0.8,
                v_buff=0.48,
                bracket_h_buff=0.15,
                bracket_v_buff=0.12,
            )
            matrix.scale(0.72)
            return matrix, delta_entries

        base_matrix = build_base_matrix()
        delta_matrix, delta_entries = build_delta_matrix()
        plus_sign = MathTex("+", font_size=34, color=WHITE)
        delta_matrix.to_corner(UR, buff=0.42)
        plus_sign.next_to(delta_matrix, LEFT, buff=0.26)
        base_matrix.next_to(plus_sign, LEFT, buff=0.26)
        plus_sign.move_to((base_matrix.get_right() + delta_matrix.get_left()) / 2)

        self.play(Create(plane), run_time=1.0)
        self.play(
            Succession(
                Create(stroke_a),
                LaggedStart(
                    *[FadeIn(dot, scale=0.6) for dot in sample_dots_a],
                    lag_ratio=0.08,
                ),
            ),
            run_time=1.25,
        )
        self.play(
            Succession(
                Create(stroke_b),
                LaggedStart(
                    *[FadeIn(dot, scale=0.6) for dot in sample_dots_b],
                    lag_ratio=0.08,
                ),
            ),
            run_time=1.25,
        )
        self.play(Write(base_matrix), run_time=1.0)
        self.play(
            AnimationGroup(
                FadeIn(plus_sign, shift=RIGHT * 0.08),
                FadeIn(delta_matrix, shift=RIGHT * 0.08),
                lag_ratio=0.12,
            ),
            run_time=0.9,
        )

        for delta_row in delta_entries:
            for entry in delta_row:
                if entry is not None:
                    entry.add_updater(lambda m: m.set_value(delta_tracker.get_value()))

        rng = random.Random(7)
        delta = rng.uniform(0.35, 0.55)
        translation_vector = plane.c2p(delta, delta) - plane.c2p(0, 0)
        translated_group = VGroup(stroke_a, stroke_b, sample_dots_a, sample_dots_b)
        self.play(
            translated_group.animate.shift(translation_vector),
            delta_tracker.animate.set_value(delta),
            run_time=1.0,
        )
        self.wait(2)
