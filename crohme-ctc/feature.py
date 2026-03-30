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
                "stroke_color": GREY_B,
                "stroke_opacity": 0.35,
                "stroke_width": 1,
            },
            faded_line_ratio=2,
            axis_config={
                "color": WHITE,
                "stroke_width": 2,
            },
        )
        plane.add_coordinates(
            list(range(2, x_max + 1, 2)),
            list(range(2, y_max + 1, 2)),
            font_size=22,
        )
        plane.center()

        x_label = Tex(r"\text{x position}", font_size=30)
        x_label.next_to(plane.x_axis.get_end(), LEFT + UP, buff=0.18)
        y_label = Tex(r"\text{y position}", font_size=30)
        y_label.next_to(plane.y_axis.get_end(), RIGHT + DOWN, buff=0.18)
        origin_label = MathTex("0").scale(0.65)
        origin_label.next_to(plane.c2p(0, 0), UR, buff=0.1)

        stroke_a_points, stroke_b_points = get_curvy_x_strokes()
        stroke_a = self.build_stroke(plane, stroke_a_points, WHITE)
        stroke_b = self.build_stroke(plane, stroke_b_points, WHITE)

        sample_dots_a = VGroup(
            *[Dot(plane.c2p(x, y), radius=0.045, color=RED) for x, y in stroke_a_points]
        )
        sample_dots_b = VGroup(
            *[Dot(plane.c2p(x, y), radius=0.045, color=TEAL) for x, y in stroke_b_points]
        )

        stroke_matrix = Matrix(
            [
                [r"p_{1,1}", r"p_{1,2}", r"\cdots", r"p_{1,8}"],
                [r"p_{2,1}", r"p_{2,2}", r"\cdots", r"p_{2,8}"],
            ],
            h_buff=0.55,
            v_buff=0.55,
            bracket_h_buff=0.15,
            bracket_v_buff=0.12,
            element_to_mobject=MathTex,
            element_to_mobject_config={"font_size": 24},
        )
        stroke_matrix.scale(0.72)
        stroke_matrix.move_to(plane.c2p(12.4, 5.1))
        stroke_matrix.get_rows()[0].set_color(RED)
        stroke_matrix.get_rows()[1].set_color(TEAL)

        self.play(Create(plane), run_time=1.0)
        self.play(Write(origin_label), FadeIn(x_label), FadeIn(y_label), run_time=0.6)
        self.play(
            AnimationGroup(
                Create(stroke_a),
                LaggedStart(
                    *[FadeIn(dot, scale=0.6) for dot in sample_dots_a],
                    lag_ratio=0.08,
                ),
                lag_ratio=0.0,
            ),
            run_time=1.0,
        )
        self.play(
            AnimationGroup(
                Create(stroke_b),
                LaggedStart(
                    *[FadeIn(dot, scale=0.6) for dot in sample_dots_b],
                    lag_ratio=0.08,
                ),
                lag_ratio=0.0,
            ),
            run_time=1.0,
        )
        self.play(Write(stroke_matrix), run_time=1.0)
        self.wait(2)
