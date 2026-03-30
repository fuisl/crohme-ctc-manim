from pathlib import Path

from manim import *


class Recap(Scene):
    def load_symbol(self, filename: str, height: float) -> SVGMobject:
        svg_path = Path(__file__).resolve().parent / "assets" / filename
        symbol = SVGMobject(str(svg_path))
        symbol.set_fill(WHITE, opacity=1)
        symbol.set_stroke(WHITE, width=0.6, opacity=0.5)
        symbol.scale_to_fit_height(height)
        return symbol

    def sample_dots_on_symbol(self, symbol: SVGMobject) -> VGroup:
        paths = list(symbol.family_members_with_points())
        sample_plan = [
            (0, [0.04, 0.12, 0.20, 0.30, 0.40, 0.52, 0.64, 0.78, 0.90]),
            (1, [0.10, 0.22, 0.36, 0.50, 0.64, 0.78, 0.90]),
        ]
        dots = VGroup()
        for path_index, alphas in sample_plan:
            path = paths[path_index]
            for alpha in alphas:
                dots.add(
                    Dot(
                        path.point_from_proportion(alpha),
                        color=YELLOW,
                        radius=0.038,
                    )
                )
        return dots

    def make_token_chip(self, tex: str, color: ManimColor) -> VGroup:
        label = MathTex(tex, color=color).scale(0.7)
        box = RoundedRectangle(
            corner_radius=0.12,
            width=label.width + 0.34,
            height=label.height + 0.24,
            color=color,
            stroke_width=1.8,
        )
        label.move_to(box.get_center())
        return VGroup(box, label)

    def make_point_list(self) -> tuple[VGroup, VGroup]:
        point_list = Matrix(
            [["p_1"], ["p_2"], [r"\vdots"], ["p_n"]],
            v_buff=0.65,
            bracket_h_buff=0.12,
            bracket_v_buff=0.12,
            left_bracket="[",
            right_bracket="]",
            element_to_mobject=MathTex,
            element_to_mobject_config={"color": WHITE},
            bracket_config={"stroke_width": 1.2, "color": WHITE},
        )
        return point_list, point_list.get_entries()

    def make_horizontal_arrow(self, left_obj: Mobject, right_obj: Mobject) -> Arrow:
        y_level = (left_obj.get_center()[1] + right_obj.get_center()[1]) / 2
        start = np.array([left_obj.get_right()[0] + 0.12, y_level, 0])
        end = np.array([right_obj.get_left()[0] - 0.12, y_level, 0])
        return Arrow(
            start,
            end,
            buff=0,
            stroke_width=2.4,
            max_tip_length_to_length_ratio=0.16,
        )

    def construct(self):
        title = Tex(r"\textit{Quick Recap}", font_size=36)
        title.to_edge(UP, buff=0.35)

        handwritten = self.load_symbol("x2.svg", height=1.65)

        point_list, point_entries = self.make_point_list()

        rnn_text = MathTex("RNN", color=GREEN)
        rnn_box = SurroundingRectangle(
            rnn_text,
            color=GREEN,
            buff=0.22,
            corner_radius=0.18,
        )
        rnn_group = VGroup(rnn_text, rnn_box)

        token_chips = VGroup(
            self.make_token_chip(r"x", BLUE),
            self.make_token_chip(r"\mathrm{Sup}", ORANGE),
            self.make_token_chip(r"2", BLUE),
        )
        token_chips.arrange(RIGHT, buff=0.22)
        token_outline = DashedVMobject(
            SurroundingRectangle(
                token_chips,
                color=GREY_B,
                buff=0.34,
                corner_radius=0.18,
            ),
            num_dashes=28,
            dashed_ratio=0.5,
            equal_lengths=True,
            color=GREY_B,
        )
        token_group = VGroup(token_outline, token_chips)

        pipeline = VGroup(handwritten, point_list, rnn_group, token_group)
        pipeline.arrange(RIGHT, buff=1.2, aligned_edge=ORIGIN)
        pipeline.move_to(UP * 0.18 + LEFT * 0.15)

        sample_dots = self.sample_dots_on_symbol(handwritten)

        rebuilt = MathTex("x", "^2")
        rebuilt.next_to(token_group, DOWN, buff=1.55)
        rebuilt_box = RoundedRectangle(
            width=1,
            height=1,
            corner_radius=0.12,
            color=WHITE,
            stroke_width=2,
        )
        rebuilt_box.move_to(rebuilt)

        latex_label = Tex(r"\LaTeX", font_size=26, color=BLUE_B)
        caption = Tex(r"\text{machine understandable}", font_size=22, color=GREY_B)
        caption_group = VGroup(latex_label, caption)
        caption_group.arrange(DOWN, buff=0.18)
        caption_group.next_to(rebuilt_box, DOWN, buff=0.45)

        arrow_1 = self.make_horizontal_arrow(handwritten, point_list)
        arrow_2 = self.make_horizontal_arrow(point_list, rnn_group)
        arrow_3 = self.make_horizontal_arrow(rnn_group, token_group)
        arrow_down = Arrow(
            token_group.get_bottom() + DOWN * 0.05,
            rebuilt_box.get_top() + UP * 0.05,
            buff=0.08,
            stroke_width=2.4,
            max_tip_length_to_length_ratio=0.16,
        )
        arrow_down.set_color(GREY_B)
        arrow_down.set_opacity(0.35)
        arrow_caption = Arrow(
            rebuilt_box.get_bottom() + DOWN * 0.03,
            caption_group.get_top() + UP * 0.03,
            buff=0.05,
            stroke_width=2.0,
            max_tip_length_to_length_ratio=0.16,
        )
        arrow_caption.set_color(GREY_B)
        arrow_caption.set_opacity(0.35)

        self.play(Write(title), run_time=0.8)
        self.play(FadeIn(handwritten, shift=RIGHT * 0.15), run_time=0.7)
        self.play(
            LaggedStart(*[FadeIn(dot, scale=0.5) for dot in sample_dots], lag_ratio=0.15),
            run_time=0.8,
        )

        self.play(Create(arrow_1), run_time=0.45)
        self.play(FadeIn(point_list.get_brackets()), run_time=0.3)
        point_sources = [
            VGroup(*sample_dots[:4]),
            VGroup(*sample_dots[4:8]),
            VGroup(*sample_dots[8:12]),
            VGroup(*sample_dots[12:]),
        ]
        for source, entry in zip(point_sources, point_entries):
            self.play(ReplacementTransform(source, entry), run_time=0.32)

        self.play(Create(arrow_2), FadeIn(rnn_group, shift=UP * 0.08), run_time=0.6)
        self.play(
            ShowPassingFlash(arrow_2.copy().set_color(YELLOW).set_stroke(width=3.2)),
            run_time=0.55,
        )

        self.play(Create(arrow_3), run_time=0.45)
        self.play(Create(token_outline), run_time=0.45)
        for chip in token_chips:
            self.play(TransformFromCopy(rnn_group, chip), run_time=0.28)

        self.play(
            AnimationGroup(
                FadeIn(arrow_down),
                Create(rebuilt_box),
                TransformFromCopy(token_chips[0], rebuilt[0]),
                TransformFromCopy(VGroup(token_chips[1], token_chips[2]), rebuilt[1]),
                FadeIn(arrow_caption),
                FadeIn(caption_group, shift=UP * 0.08),
                lag_ratio=0.08,
            ),
            run_time=1.15,
        )
        self.wait(2)
        self.play(
            FadeOut(arrow_down),
            FadeOut(rebuilt_box),
            FadeOut(rebuilt),
            FadeOut(arrow_caption),
            FadeOut(caption_group),
            run_time=0.4,
        )
        self.wait(1.4)
