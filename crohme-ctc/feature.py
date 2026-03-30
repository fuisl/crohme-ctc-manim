import numpy as np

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


def get_curvy_e_points() -> list[tuple[float, float]]:
    return [
        (3.10, 2.05),
        (2.92, 2.02),
        (2.70, 1.98),
        (2.46, 1.94),
        (2.22, 1.91),
        (2.00, 1.95),
        (1.84, 2.08),
        (1.78, 2.28),
        (1.84, 2.50),
        (2.02, 2.66),
        (2.28, 2.74),
        (2.56, 2.73),
        (2.80, 2.64),
        (2.97, 2.49),
        (3.04, 2.28),
        (2.99, 2.07),
        (2.84, 1.89),
        (2.60, 1.78),
        (2.32, 1.74),
        (2.06, 1.80),
        (1.86, 1.96),
        (1.76, 2.20),
        (1.76, 2.48),
        (1.86, 2.74),
        (2.06, 2.96),
        (2.34, 3.10),
        (2.66, 3.16),
        (2.96, 3.12),
        (3.20, 2.98),
    ]


def get_pi_trace_strokes() -> list[list[tuple[float, float]]]:
    return [
        [
            (542, 222),
            (550, 222),
            (552, 222),
            (555, 223),
            (558, 223),
            (561, 223),
            (563, 224),
            (566, 224),
            (569, 224),
            (572, 225),
            (575, 225),
            (578, 226),
            (580, 226),
            (581, 226),
            (582, 226),
            (583, 227),
            (583, 226),
        ],
        [
            (562, 226),
            (557, 231),
            (556, 234),
            (555, 237),
            (554, 240),
            (552, 243),
            (551, 246),
            (550, 249),
            (549, 252),
            (548, 254),
            (547, 256),
            (547, 258),
            (546, 259),
            (546, 261),
            (546, 263),
        ],
        [
            (572, 227),
            (568, 232),
            (568, 234),
            (567, 236),
            (566, 238),
            (566, 241),
            (565, 243),
            (565, 246),
            (565, 248),
            (565, 251),
            (565, 254),
            (565, 256),
            (566, 257),
        ],
    ]


def downsample_stroke(
    points: list[tuple[float, float]],
    step: int = 2,
) -> list[tuple[float, float]]:
    sampled = points[::step]
    if sampled[-1] != points[-1]:
        sampled.append(points[-1])
    return sampled


def normalize_strokes(
    strokes: list[list[tuple[float, float]]],
    target_width: float,
    target_height: float,
) -> list[list[tuple[float, float]]]:
    all_points = np.array([point for stroke in strokes for point in stroke], dtype=float)
    mins = all_points.min(axis=0)
    maxs = all_points.max(axis=0)
    center = (mins + maxs) / 2
    span = np.maximum(maxs - mins, 1e-6)
    scale = min(target_width / span[0], target_height / span[1])

    normalized_strokes: list[list[tuple[float, float]]] = []
    for stroke in strokes:
        normalized_strokes.append(
            [
                (
                    float((x - center[0]) * scale),
                    float(-(y - center[1]) * scale),
                )
                for x, y in stroke
            ]
        )
    return normalized_strokes


def concatenate_strokes(
    strokes: list[list[tuple[float, float]]],
) -> list[tuple[float, float]]:
    concatenated: list[tuple[float, float]] = []
    for stroke in strokes:
        if not concatenated:
            concatenated.extend(stroke)
        else:
            concatenated.extend(stroke)
    return concatenated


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

        delta_x_tracker = ValueTracker(0.0)
        delta_y_tracker = ValueTracker(0.0)

        matrix_rows = [
            format_point(stroke_a_points[0]),
            format_point(stroke_a_points[1]),
            [r"\vdots", r"\vdots"],
            format_point(stroke_b_points[0]),
            format_point(stroke_b_points[1]),
        ]
        matrix_value_rows = [
            list(stroke_a_points[0]),
            list(stroke_a_points[1]),
            None,
            list(stroke_b_points[0]),
            list(stroke_b_points[1]),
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
            matrix.scale(0.62)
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
            matrix.scale(0.62)
            return matrix, delta_entries

        def build_sum_matrix() -> tuple[MobjectMatrix, list[list[DecimalNumber | None]]]:
            entry_rows: list[list[Mobject]] = []
            sum_entries: list[list[DecimalNumber | None]] = []
            for row_index, row in enumerate(matrix_value_rows):
                current_row: list[Mobject] = []
                current_sum_row: list[DecimalNumber | None] = []
                if row is None:
                    for _ in range(2):
                        current_row.append(MathTex(r"\vdots", font_size=24, color=GREY_A))
                        current_sum_row.append(None)
                else:
                    for col_index, value in enumerate(row):
                        entry = DecimalNumber(
                            value,
                            num_decimal_places=2,
                            color=row_color(row_index),
                            font_size=24,
                            edge_to_fix=ORIGIN,
                        )
                        current_row.append(entry)
                        current_sum_row.append(entry)
                entry_rows.append(current_row)
                sum_entries.append(current_sum_row)

            matrix = MobjectMatrix(
                entry_rows,
                h_buff=0.8,
                v_buff=0.48,
                bracket_h_buff=0.15,
                bracket_v_buff=0.12,
            )
            matrix.scale(0.62)
            return matrix, sum_entries

        base_matrix = build_base_matrix()
        delta_matrix, delta_entries = build_delta_matrix()
        sum_matrix, sum_entries = build_sum_matrix()
        plus_sign = MathTex("+", font_size=34, color=WHITE)
        equals_sign = MathTex("=", font_size=34, color=WHITE)
        model_input_label = Tex(
            r"\text{input to the model}",
            font_size=18,
            color=GREY_A,
        )

        sum_matrix.to_corner(UR, buff=0.38).shift(DOWN * 0.12)
        model_input_label.next_to(sum_matrix, UP, buff=0.14)
        equals_sign.next_to(sum_matrix, LEFT, buff=0.18)
        delta_matrix.next_to(equals_sign, LEFT, buff=0.18)
        plus_sign.next_to(delta_matrix, LEFT, buff=0.18)
        base_matrix.next_to(plus_sign, LEFT, buff=0.18)
        plus_sign.move_to((base_matrix.get_right() + delta_matrix.get_left()) / 2)
        equals_sign.move_to((delta_matrix.get_right() + sum_matrix.get_left()) / 2)

        self.play(Create(plane), run_time=2.0)
        self.wait(0.8)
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
        self.play(
            AnimationGroup(
                FadeIn(equals_sign, shift=RIGHT * 0.08),
                FadeIn(sum_matrix, shift=RIGHT * 0.08),
                FadeIn(model_input_label, shift=UP * 0.08),
                lag_ratio=0.12,
            ),
            run_time=0.85,
        )

        for row_index, delta_row in enumerate(delta_entries):
            for col_index, entry in enumerate(delta_row):
                if entry is not None:
                    if col_index == 0:
                        entry.add_updater(
                            lambda m: m.set_value(delta_x_tracker.get_value())
                        )
                    else:
                        entry.add_updater(
                            lambda m: m.set_value(delta_y_tracker.get_value())
                        )
        for row_index, sum_row in enumerate(sum_entries):
            row_values = matrix_value_rows[row_index]
            if row_values is None:
                continue
            base_x, base_y = row_values
            sum_row[0].add_updater(
                lambda m, base_x=base_x: m.set_value(
                    base_x + delta_x_tracker.get_value()
                )
            )
            sum_row[1].add_updater(
                lambda m, base_y=base_y: m.set_value(
                    base_y + delta_y_tracker.get_value()
                )
            )

        moving_group = VGroup(stroke_a, stroke_b, sample_dots_a, sample_dots_b)

        def style_shadow_item(
            item: Mobject,
            line_opacity: float,
            dot_opacity: float,
        ) -> None:
            if isinstance(item, Dot):
                item.set_color(GREY_B)
                item.set_fill(GREY_B, opacity=dot_opacity)
                item.set_stroke(GREY_B, opacity=dot_opacity)
                return

            if item.submobjects:
                for sub_item in item.submobjects:
                    style_shadow_item(sub_item, line_opacity, dot_opacity)
                return

            if hasattr(item, "set_stroke"):
                item.set_stroke(color=GREY_B, opacity=line_opacity)
            if hasattr(item, "set_fill"):
                item.set_fill(opacity=0)

        def make_shadow(
            group: VGroup,
            line_opacity: float = 0.22,
            dot_opacity: float = 0.16,
        ) -> VGroup:
            shadow = group.copy()
            style_shadow_item(shadow, line_opacity, dot_opacity)
            return shadow

        reference_group = make_shadow(moving_group, line_opacity=0.22, dot_opacity=0.14)
        shadow_history = VGroup(reference_group)
        self.play(FadeIn(reference_group), run_time=0.35)
        self.bring_to_front(stroke_a, stroke_b, sample_dots_a, sample_dots_b)

        original_center = moving_group.get_center().copy()
        original_center_coord = plane.p2c(original_center)[:2]

        def build_displacement_overlay() -> VGroup:
            current_center = moving_group.get_center()
            if np.linalg.norm(current_center - original_center) < 1e-3:
                return VGroup()

            corner = np.array([current_center[0], original_center[1], 0.0])
            arrow = Arrow(
                original_center,
                current_center,
                buff=0.12,
                stroke_width=3,
                color=YELLOW,
                max_stroke_width_to_length_ratio=8,
            )
            dx_line = DashedLine(
                original_center,
                corner,
                dash_length=0.08,
                dashed_ratio=0.55,
                color=YELLOW,
                stroke_width=1.8,
            )
            dy_line = DashedLine(
                corner,
                current_center,
                dash_length=0.08,
                dashed_ratio=0.55,
                color=YELLOW,
                stroke_width=1.8,
            )

            elbow_size = 0.16
            elbow = VGroup(
                DashedLine(
                    corner + LEFT * elbow_size,
                    corner,
                    dash_length=0.04,
                    dashed_ratio=0.55,
                    color=YELLOW,
                    stroke_width=1.8,
                ),
                DashedLine(
                    corner,
                    corner + UP * elbow_size,
                    dash_length=0.04,
                    dashed_ratio=0.55,
                    color=YELLOW,
                    stroke_width=1.8,
                ),
            )

            dx_label = MathTex(r"\Delta x", font_size=24, color=YELLOW)
            dx_label.next_to(
                dx_line,
                DOWN if current_center[1] >= original_center[1] else UP,
                buff=0.08,
            )
            dy_label = MathTex(r"\Delta y", font_size=24, color=YELLOW)
            dy_label.next_to(
                dy_line,
                RIGHT if current_center[0] >= original_center[0] else LEFT,
                buff=0.08,
            )
            return VGroup(dx_line, dy_line, elbow, arrow, dx_label, dy_label)

        displacement_overlay = always_redraw(build_displacement_overlay)
        self.add(displacement_overlay)

        target_coords = [
            (10.9, 2.45),
            (3.0, 6.35),
            (7.65, 4.25),
        ]

        for index, (target_x, target_y) in enumerate(target_coords):
            target_center = plane.c2p(target_x, target_y)
            dx = target_x - original_center_coord[0]
            dy = target_y - original_center_coord[1]
            self.play(
                moving_group.animate.shift(target_center - moving_group.get_center()),
                delta_x_tracker.animate.set_value(dx),
                delta_y_tracker.animate.set_value(dy),
                run_time=1.0,
            )
            landing_shadow = make_shadow(
                moving_group,
                line_opacity=0.28,
                dot_opacity=0.18,
            )
            shadow_history.add(landing_shadow)
            self.play(FadeIn(landing_shadow), run_time=0.18)
            self.bring_to_front(
                stroke_a,
                stroke_b,
                sample_dots_a,
                sample_dots_b,
                displacement_overlay,
                base_matrix,
                plus_sign,
                delta_matrix,
                equals_sign,
                sum_matrix,
                model_input_label,
            )
            if index < len(target_coords) - 1:
                self.wait(0.25)

        question_overlay = Rectangle(
            width=config.frame_width,
            height=config.frame_height,
            stroke_width=0,
            fill_color=GREY_E,
            fill_opacity=0.88,
        )
        question_overlay.move_to(ORIGIN)
        question_one = Tex(
            r"\text{How can we represent it the same way?}",
            font_size=36,
            color=WHITE,
        )
        question_two = Tex(
            r"\text{How do we extract the feature of }x\text{?}",
            font_size=36,
            color=WHITE,
        )
        question_one.move_to(ORIGIN)
        question_two.move_to(ORIGIN)

        self.play(FadeOut(displacement_overlay), run_time=0.3)
        self.remove(displacement_overlay)

        shadow_boxes = VGroup(
            *[
                SurroundingRectangle(
                    shadow,
                    color=GREY_A,
                    buff=0.14,
                    stroke_width=1.4,
                )
                for shadow in shadow_history
            ]
        )
        same_x_label = Tex(
            r"\text{Those are the same }x",
            font_size=30,
            color=GREY_A,
        )
        same_x_label.to_edge(DOWN, buff=0.3).shift(LEFT * 2.4)

        sum_highlight = SurroundingRectangle(
            sum_matrix,
            color=YELLOW,
            buff=0.12,
            stroke_width=1.8,
        )
        changing_label = Tex(
            r"\text{changing values}",
            font_size=22,
            color=YELLOW,
        )
        changing_label.next_to(sum_matrix, DOWN, buff=0.18)

        self.play(
            LaggedStart(*[Create(box) for box in shadow_boxes], lag_ratio=0.08),
            FadeIn(same_x_label, shift=UP * 0.1),
            run_time=0.7,
        )
        self.wait(0.8)
        self.play(
            Create(sum_highlight),
            FadeIn(changing_label, shift=UP * 0.08),
            run_time=0.45,
        )
        self.wait(0.9)
        self.play(
            FadeOut(shadow_boxes),
            FadeOut(same_x_label),
            FadeOut(sum_highlight),
            FadeOut(changing_label),
            FadeIn(question_overlay),
            FadeIn(question_one, shift=UP * 0.12),
            run_time=0.45,
        )
        self.wait(3)
        self.play(TransformMatchingShapes(question_one, question_two), run_time=2.0)
        self.wait(2)

class FeatureExtraction(Scene):
    def construct(self):
        intro_question = Tex(
            r"\text{How do we human know how to write this letter }x\text{?}",
            font_size=34,
            color=WHITE,
        )
        intro_question.scale_to_fit_width(config.frame_width - 1.0)
        intro_question.to_edge(UP, buff=0.45)
        movement_question = Tex(
            r"\text{How do we extract movement?}",
            font_size=34,
            color=WHITE,
        )
        movement_question.scale_to_fit_height(intro_question.height)
        movement_question.move_to(intro_question)
        feature_extraction_question = Tex(
            r"\text{Feature Extraction}",
            font_size=34,
            color=WHITE,
        )
        feature_extraction_question.scale_to_fit_height(intro_question.height)
        feature_extraction_question.move_to(intro_question)

        stroke_a_points, stroke_b_points = get_curvy_x_strokes()

        def build_stroke(
            points: list[tuple[float, float]],
            color: ManimColor,
            stroke_width: float = 12,
        ) -> VMobject:
            stroke = VMobject(color=color, stroke_width=stroke_width)
            stroke.set_points_smoothly(
                [np.array([x, y, 0.0]) for x, y in points]
            )
            return stroke

        def build_movement_steps(
            points: list[tuple[float, float]],
            color: ManimColor,
        ) -> VGroup:
            point_array = [np.array([x, y, 0.0]) for x, y in points]
            arrows = VGroup(
                *[
                    Arrow(
                        start,
                        end,
                        buff=0.04,
                        color=color,
                        stroke_width=4,
                        tip_length=0.09,
                        max_stroke_width_to_length_ratio=5,
                        max_tip_length_to_length_ratio=0.22,
                    )
                    for start, end in zip(point_array[:-1], point_array[1:])
                ]
            )
            return arrows

        stroke_a = build_stroke(stroke_a_points, WHITE)
        stroke_b = build_stroke(stroke_b_points, WHITE)
        movement_points = stroke_a_points + list(reversed(stroke_b_points))
        movement_arrows = build_movement_steps(movement_points, BLUE)
        letter_x = VGroup(stroke_a, stroke_b)
        visual_group = VGroup(letter_x, movement_arrows)
        target_x_size = min(config.frame_width, config.frame_height) / 5
        visual_group.scale_to_fit_width(target_x_size)
        if letter_x.height > target_x_size:
            visual_group.scale_to_fit_height(target_x_size)
        visual_group.move_to(ORIGIN)

        answer = Tex(
            r"\text{Movement}",
            font_size=32,
            color=BLUE,
        )
        normalized_answer_blue = Tex(
            r"\text{Normalized Movement}",
            font_size=32,
            color=BLUE,
        )
        orange_answer = Tex(
            r"\text{Movement}",
            font_size=32,
            color=ORANGE,
        )
        normalized_answer_orange = Tex(
            r"\text{Normalized Movement}",
            font_size=32,
            color=ORANGE,
        )
        formula_anchor = np.array([config.frame_width * 0.3, -0.15, 0.0])

        delta_entries = [
            [
                MathTex(r"\Delta x_1", font_size=24, color=BLUE),
                MathTex(r"\Delta y_1", font_size=24, color=BLUE),
            ],
            [
                MathTex(r"\Delta x_2", font_size=24, color=BLUE),
                MathTex(r"\Delta y_2", font_size=24, color=BLUE),
            ],
            [
                MathTex(r"\vdots", font_size=24, color=GREY_A),
                MathTex(r"\vdots", font_size=24, color=GREY_A),
            ],
            [
                MathTex(r"\Delta x_n", font_size=24, color=BLUE),
                MathTex(r"\Delta y_n", font_size=24, color=BLUE),
            ],
        ]
        delta_list_formula = MobjectMatrix(
            delta_entries,
            h_buff=0.7,
            v_buff=0.4,
            bracket_h_buff=0.15,
            bracket_v_buff=0.12,
        )
        delta_list_formula.scale(0.72)
        delta_list_formula.move_to(formula_anchor)
        delta_list_formula.set_x(formula_anchor[0])

        compact_formula = MathTex(
            r"\left(\Delta x, \Delta y\right)",
            font_size=30,
            color=BLUE,
        )
        compact_formula.move_to(formula_anchor)
        compact_formula.set_x(formula_anchor[0])

        orange_compact_formula = MathTex(
            r"\left(\Delta x, \Delta y\right)",
            font_size=30,
            color=ORANGE,
        )
        orange_compact_formula.move_to(formula_anchor)
        orange_compact_formula.set_x(formula_anchor[0])

        answer.next_to(delta_list_formula, UP, buff=0.28)
        answer.set_x(formula_anchor[0])
        normalized_answer_blue.move_to(answer)
        orange_answer.move_to(answer)
        normalized_answer_orange.move_to(answer)

        plane = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            x_length=config.frame_width * 0.36,
            y_length=config.frame_height * 0.62,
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
        plane.move_to(LEFT * (config.frame_width / 4))

        mapped_arrows = VGroup()
        normalized_arrows = VGroup()
        normalization_vector = MathTex(
            r"\left(\frac{\Delta x}{d}, \frac{\Delta y}{d}\right)",
            font_size=28,
            color=BLUE,
        )
        normalization_distance = MathTex(
            r"d=\sqrt{\Delta x^2+\Delta y^2}",
            font_size=24,
            color=GREY_A,
        )
        normalization_group = VGroup(normalization_vector, normalization_distance)
        normalization_group.arrange(DOWN, buff=0.12)
        normalization_vector.set_x(formula_anchor[0])
        normalization_distance.set_x(formula_anchor[0])
        normalization_group.move_to(formula_anchor)

        orange_normalization_vector = MathTex(
            r"\left(\frac{\Delta x}{d}, \frac{\Delta y}{d}\right)",
            font_size=28,
            color=ORANGE,
        )
        orange_normalization_distance = MathTex(
            r"d=\sqrt{\Delta x^2+\Delta y^2}",
            font_size=24,
            color=GREY_A,
        )
        orange_normalization_group = VGroup(
            orange_normalization_vector,
            orange_normalization_distance,
        )
        orange_normalization_group.arrange(DOWN, buff=0.12)
        orange_normalization_vector.set_x(formula_anchor[0])
        orange_normalization_distance.set_x(formula_anchor[0])
        orange_normalization_group.move_to(formula_anchor)

        sampled_pi_strokes = [
            downsample_stroke(stroke, step=2)
            for stroke in get_pi_trace_strokes()
        ]
        normalized_pi_strokes = normalize_strokes(
            sampled_pi_strokes,
            target_width=target_x_size,
            target_height=target_x_size,
        )
        concatenated_pi_stroke = [concatenate_strokes(normalized_pi_strokes)]
        x_compare_arrows = build_movement_steps(movement_points, BLUE)
        x_compare_arrows.scale_to_fit_width(target_x_size)
        if x_compare_arrows.height > target_x_size:
            x_compare_arrows.scale_to_fit_height(target_x_size)
        x_compare_arrows.move_to(ORIGIN)

        def build_arrow_strokes(
            strokes: list[list[tuple[float, float]]],
            color: ManimColor,
        ) -> tuple[VGroup, VGroup]:
            stroke_groups = VGroup()
            flat_group = VGroup()
            for stroke in strokes:
                stroke_group = VGroup(
                    *[
                        Arrow(
                            np.array([start[0], start[1], 0.0]),
                            np.array([end[0], end[1], 0.0]),
                            buff=0.02,
                            color=color,
                            stroke_width=4,
                            tip_length=0.09,
                            max_stroke_width_to_length_ratio=5,
                            max_tip_length_to_length_ratio=0.22,
                        )
                        for start, end in zip(stroke[:-1], stroke[1:])
                    ]
                )
                stroke_groups.add(stroke_group)
                flat_group.add(*stroke_group)
            return stroke_groups, flat_group

        pi_stroke_groups, pi_movement_arrows = build_arrow_strokes(
            concatenated_pi_stroke,
            ORANGE,
        )
        pi_stroke_groups.move_to(ORIGIN)
        pi_compare_arrows = pi_movement_arrows.copy()
        pi_mapped_arrows = VGroup()
        orange_normalized_arrows = VGroup()
        focus_label = MathTex(r"\pi", font_size=40, color=ORANGE)
        focus_label.move_to(DOWN * (target_x_size * 1.05))
        x_focus_label = MathTex("x", font_size=40, color=BLUE)
        x_focus_label.move_to(focus_label)
        pi_focus_label = MathTex(r"\pi", font_size=40, color=ORANGE)
        pi_focus_label.move_to(focus_label)
        final_x_label = MathTex("x", font_size=40, color=BLUE)
        final_pi_label = MathTex(r"\pi", font_size=40, color=ORANGE)
        formula_display = delta_list_formula

        current_question = intro_question
        self.play(FadeIn(current_question, shift=UP * 0.12), run_time=0.8)
        self.play(Create(stroke_a), Create(stroke_b), run_time=1.2)
        self.wait(1)
        self.play(
            FadeIn(answer, shift=UP * 0.12),
            FadeIn(formula_display, shift=RIGHT * 0.12),
            run_time=0.8,
        )
        for arrow in movement_arrows:
            self.play(GrowArrow(arrow), run_time=0.35)
            self.wait(0.3)
        self.wait(2.0)
        self.play(
            ReplacementTransform(current_question, movement_question),
            Transform(formula_display, compact_formula),
            run_time=1.2,
        )
        current_question = movement_question
        self.play(FadeOut(letter_x), run_time=0.6)
        self.wait(1.0)
        self.play(Create(plane), run_time=1.2)

        plane_origin = plane.c2p(0, 0)
        mapped_scale_factor = 1.8
        for arrow in movement_arrows:
            mapped_arrow = arrow.copy()
            mapped_arrow.scale(mapped_scale_factor, about_point=mapped_arrow.get_start())
            mapped_arrow.shift(plane_origin - mapped_arrow.get_start())
            mapped_arrows.add(mapped_arrow)
            self.play(TransformFromCopy(arrow, mapped_arrow), run_time=0.35)

        normalized_display_length = plane.x_axis.get_unit_size() * 1.2
        for mapped_arrow in mapped_arrows:
            vector = mapped_arrow.get_end() - mapped_arrow.get_start()
            length = np.linalg.norm(vector)
            if length < 1e-6:
                normalized_arrow = mapped_arrow.copy()
            else:
                direction = vector / length
                normalized_arrow = Arrow(
                    plane_origin,
                    plane_origin + direction * normalized_display_length,
                    buff=0,
                    color=BLUE,
                    stroke_width=4,
                    tip_length=0.12,
                    max_stroke_width_to_length_ratio=5,
                    max_tip_length_to_length_ratio=0.22,
                )
            normalized_arrows.add(normalized_arrow)
        self.wait(3)
        self.play(
            Transform(answer, normalized_answer_blue),
            Transform(formula_display, normalization_group),
            *[
                Transform(mapped_arrow, normalized_arrow)
                for mapped_arrow, normalized_arrow in zip(mapped_arrows, normalized_arrows)
            ],
            run_time=1.2,
        )
        self.wait(1.0)
        self.play(
            FadeOut(movement_arrows),
            mapped_arrows.animate.set_opacity(0.18),
            Transform(answer, orange_answer),
            Transform(formula_display, orange_compact_formula),
            run_time=0.8,
        )
        for stroke_group in pi_stroke_groups:
            self.play(
                LaggedStart(*[GrowArrow(arrow) for arrow in stroke_group], lag_ratio=0.08),
                run_time=0.35,
            )
        self.wait(0.4)
        for arrow in pi_movement_arrows:
            mapped_arrow = arrow.copy()
            mapped_arrow.scale(mapped_scale_factor, about_point=mapped_arrow.get_start())
            mapped_arrow.shift(plane_origin - mapped_arrow.get_start())
            pi_mapped_arrows.add(mapped_arrow)
        self.play(
            LaggedStart(
                *[TransformFromCopy(arrow, mapped_arrow) for arrow, mapped_arrow in zip(pi_movement_arrows, pi_mapped_arrows)],
                lag_ratio=0.04,
            ),
            mapped_arrows.animate.set_opacity(0.12),
            run_time=0.7,
        )

        orange_normalized_display_length = plane.x_axis.get_unit_size() * 1.2
        for mapped_arrow in pi_mapped_arrows:
            vector = mapped_arrow.get_end() - mapped_arrow.get_start()
            length = np.linalg.norm(vector)
            if length < 1e-6:
                normalized_arrow = mapped_arrow.copy()
            else:
                direction = vector / length
                normalized_arrow = Arrow(
                    plane_origin,
                    plane_origin + direction * orange_normalized_display_length,
                    buff=0,
                    color=ORANGE,
                    stroke_width=4,
                    tip_length=0.12,
                    max_stroke_width_to_length_ratio=5,
                    max_tip_length_to_length_ratio=0.22,
                )
            orange_normalized_arrows.add(normalized_arrow)

        self.wait(0.6)
        self.play(
            Transform(answer, normalized_answer_orange),
            Transform(formula_display, orange_normalization_group),
            *[
                Transform(mapped_arrow, normalized_arrow)
                for mapped_arrow, normalized_arrow in zip(pi_mapped_arrows, orange_normalized_arrows)
            ],
            run_time=0.8,
        )
        self.play(FadeIn(focus_label, shift=UP * 0.08), run_time=0.35)
        self.wait(1.5)
        for _ in range(2):
            self.play(
                Transform(pi_movement_arrows, x_compare_arrows),
                Transform(focus_label, x_focus_label),
                mapped_arrows.animate.set_opacity(1.0),
                pi_mapped_arrows.animate.set_opacity(0.18),
                Transform(answer, normalized_answer_blue),
                Transform(formula_display, normalization_group),
                run_time=1.0,
            )
            self.wait(1.5)
            self.play(
                Transform(pi_movement_arrows, pi_compare_arrows),
                Transform(focus_label, pi_focus_label),
                mapped_arrows.animate.set_opacity(0.18),
                pi_mapped_arrows.animate.set_opacity(1.0),
                Transform(answer, normalized_answer_orange),
                Transform(formula_display, orange_normalization_group),
                run_time=1.0,
            )
            self.wait(1.5)

        self.play(
            ReplacementTransform(current_question, feature_extraction_question),
            run_time=1.0,
        )
        current_question = feature_extraction_question
        self.wait(0.5)

        final_blue_center = LEFT * (config.frame_width * 0.22)
        final_orange_center = RIGHT * (config.frame_width * 0.22)
        final_x_label.move_to(final_blue_center + DOWN * (target_x_size * 1.35))
        final_pi_label.move_to(final_orange_center + DOWN * (target_x_size * 1.35))

        self.play(
            FadeOut(current_question),
            FadeOut(answer),
            FadeOut(formula_display),
            FadeOut(plane),
            FadeOut(pi_movement_arrows),
            FadeOut(focus_label),
            mapped_arrows.animate.set_opacity(1.0).move_to(final_blue_center),
            pi_mapped_arrows.animate.set_opacity(1.0).move_to(final_orange_center),
            FadeIn(final_x_label, shift=UP * 0.08),
            FadeIn(final_pi_label, shift=UP * 0.08),
            run_time=1.2,
        )
        self.wait(4.0)


class PiNormalizationTest(Scene):
    def construct(self):
        title = Tex(
            r"\text{Pi Trace Test}",
            font_size=36,
            color=WHITE,
        )
        title.to_edge(UP, buff=0.35)

        plane = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            x_length=config.frame_width * 0.36,
            y_length=config.frame_height * 0.62,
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
        plane.move_to(LEFT * (config.frame_width / 4))

        sampled_strokes = [
            downsample_stroke(stroke, step=2)
            for stroke in get_pi_trace_strokes()
        ]
        normalized_strokes = normalize_strokes(
            sampled_strokes,
            target_width=min(config.frame_width, config.frame_height) / 4.8,
            target_height=min(config.frame_width, config.frame_height) / 4.8,
        )
        concatenated_strokes = [concatenate_strokes(normalized_strokes)]

        def build_arrow_strokes(
            strokes: list[list[tuple[float, float]]],
            color: ManimColor,
        ) -> VGroup:
            arrow_strokes = VGroup()
            for stroke in strokes:
                arrow_strokes.add(
                    VGroup(
                        *[
                            Arrow(
                                np.array([start[0], start[1], 0.0]),
                                np.array([end[0], end[1], 0.0]),
                                buff=0.02,
                                color=color,
                                stroke_width=4,
                                tip_length=0.09,
                                max_stroke_width_to_length_ratio=5,
                                max_tip_length_to_length_ratio=0.22,
                            )
                            for start, end in zip(stroke[:-1], stroke[1:])
                        ]
                    )
                )
            return arrow_strokes

        raw_arrows = build_arrow_strokes(concatenated_strokes, ORANGE)
        raw_arrows.move_to(ORIGIN)
        mapped_arrows = VGroup()
        plane_origin = plane.c2p(0, 0)
        mapped_scale_factor = 1.8

        self.play(FadeIn(title, shift=UP * 0.1), run_time=0.6)
        self.play(Create(plane), run_time=1.0)

        for stroke_arrows in raw_arrows:
            for arrow in stroke_arrows:
                self.play(GrowArrow(arrow), run_time=0.14)

        self.wait(0.4)

        for stroke_arrows in raw_arrows:
            for arrow in stroke_arrows:
                mapped_arrow = arrow.copy()
                mapped_arrow.scale(
                    mapped_scale_factor,
                    about_point=mapped_arrow.get_start(),
                )
                mapped_arrow.shift(plane_origin - mapped_arrow.get_start())
                mapped_arrows.add(mapped_arrow)
                self.play(TransformFromCopy(arrow, mapped_arrow), run_time=0.18)

        self.wait(1.0)
