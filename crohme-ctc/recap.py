from pathlib import Path

from manim import *
from PIL import Image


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

class RecapNeuralNetBackpropagation(Scene):
    def load_symbol(self, filename: str, height: float) -> SVGMobject:
        svg_path = Path(__file__).resolve().parent / "assets" / filename
        symbol = SVGMobject(str(svg_path))
        symbol.set_fill(WHITE, opacity=1)
        symbol.set_stroke(WHITE, width=0.6, opacity=0.5)
        symbol.scale_to_fit_height(height)
        return symbol

    def load_image(self, filename: str, side_length: float) -> ImageMobject:
        image_path = Path(__file__).resolve().parent / "assets" / filename
        image = ImageMobject(str(image_path))
        image.set(width=side_length, height=side_length)
        return image

    def make_image_tiles(
        self,
        filename: str,
        frame: Mobject,
        rows: int,
        cols: int,
    ) -> VGroup:
        image_path = Path(__file__).resolve().parent / "assets" / filename
        source = Image.open(image_path).convert("RGB").resize((cols, rows))
        pixels = np.asarray(source, dtype=float) / 255.0

        tiles = VGroup()
        cell_width = frame.width / cols
        cell_height = frame.height / rows
        left = frame.get_left()[0]
        top = frame.get_top()[1]
        z = frame.get_center()[2]

        for row in range(rows):
            for col in range(cols):
                tile = Rectangle(
                    width=cell_width,
                    height=cell_height,
                    stroke_color=GREY_B,
                    stroke_width=0.25,
                    fill_color=rgb_to_color(pixels[row, col]),
                    fill_opacity=1.0,
                )
                tile.move_to(
                    np.array(
                        [
                            left + (col + 0.5) * cell_width,
                            top - (row + 0.5) * cell_height,
                            z,
                        ]
                    )
                )
                tiles.add(tile)
        return tiles

    def sample_feature_map(
        self,
        filename: str,
        rows: int,
        cols: int,
    ) -> np.ndarray:
        image_path = Path(__file__).resolve().parent / "assets" / filename
        source = Image.open(image_path).convert("L").resize((cols, rows))
        values = np.asarray(source, dtype=float) / 255.0
        return np.round(values, 1)

    def group_tiles_into_blocks(
        self,
        tiles: VGroup,
        src_rows: int,
        src_cols: int,
        out_rows: int,
        out_cols: int,
    ) -> list[VGroup]:
        row_edges = np.rint(np.linspace(0, src_rows, out_rows + 1)).astype(int)
        col_edges = np.rint(np.linspace(0, src_cols, out_cols + 1)).astype(int)
        blocks: list[VGroup] = []

        for row in range(out_rows):
            for col in range(out_cols):
                block = VGroup()
                for src_row in range(row_edges[row], row_edges[row + 1]):
                    for src_col in range(col_edges[col], col_edges[col + 1]):
                        block.add(tiles[src_row * src_cols + src_col])
                blocks.append(block)
        return blocks

    def create_grid_cells(self, frame: Mobject, rows: int, cols: int) -> VGroup:
        cells = VGroup()
        cell_width = frame.width / cols
        cell_height = frame.height / rows
        left = frame.get_left()[0]
        top = frame.get_top()[1]
        z = frame.get_center()[2]

        for row in range(rows):
            for col in range(cols):
                rect = Rectangle(
                    width=cell_width,
                    height=cell_height,
                    stroke_color=GREY_C,
                    stroke_width=0.8,
                    fill_color=BLUE_E,
                    fill_opacity=0.0,
                )
                rect.move_to(
                    np.array(
                        [
                            left + (col + 0.5) * cell_width,
                            top - (row + 0.5) * cell_height,
                            z,
                        ]
                    )
                )
                cells.add(rect)
        return cells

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

    def make_probability_column(
        self,
        header: str,
        values: list[str],
        value_colors: list[ManimColor],
    ) -> tuple[Tex, Matrix]:
        matrix = Matrix(
            [[value] for value in values],
            v_buff=0.7,
            bracket_h_buff=0.1,
            bracket_v_buff=0.08,
            element_to_mobject=MathTex,
            element_to_mobject_config={"color": WHITE},
            bracket_config={"stroke_width": 1.2, "color": WHITE},
        )
        for entry, color in zip(matrix.get_entries(), value_colors):
            entry.set_color(color)

        column_header = Tex(fr"\text{{{header}}}", font_size=22, color=GREY_B)
        column_header.next_to(matrix, UP, buff=0.16)
        column_header.set_x(matrix.get_center()[0])
        return column_header, matrix

    def make_point_list(self) -> Matrix:
        point_list = Matrix(
            [["p_1"], ["p_2"], [r"\vdots"], ["p_n"]],
            v_buff=0.6,
            bracket_h_buff=0.1,
            bracket_v_buff=0.08,
            left_bracket="[",
            right_bracket="]",
            element_to_mobject=MathTex,
            element_to_mobject_config={"color": WHITE},
            bracket_config={"stroke_width": 1.2, "color": WHITE},
        )
        return point_list

    def make_sequence_matrix(self, relation_tex: str) -> Matrix:
        sequence = Matrix(
            [["x"], [relation_tex], ["2"]],
            v_buff=0.52,
            bracket_h_buff=0.1,
            bracket_v_buff=0.08,
            left_bracket="[",
            right_bracket="]",
            element_to_mobject=MathTex,
            element_to_mobject_config={"color": WHITE},
            element_alignment_corner=ORIGIN,
            bracket_config={"stroke_width": 1.2, "color": WHITE},
        )
        entries = sequence.get_entries()
        entries[0].set_color(BLUE)
        entries[1].set_color(ORANGE)
        entries[2].set_color(BLUE)
        sequence.scale(0.78)
        return sequence

    def construct(self):
        title = Tex(r"\textit{Recap Neural Network}", font_size=36)
        subtitle = MathTex(r"\mathrm{CNN}", color=WHITE).scale(0.95)
        title_group = VGroup(title, subtitle)
        title_group.arrange(DOWN, buff=0.12)
        title_group.to_edge(UP, buff=0.28)

        image_area = Square(side_length=2.05)
        image_area.set_stroke(opacity=0)
        image_area.set_fill(opacity=0)

        rows = 10
        cols = 10

        dog_image = self.load_image("dog.jpg", side_length=image_area.side_length)
        dog_image.move_to(image_area)
        grid_cells = self.create_grid_cells(image_area, rows=rows, cols=cols)
        grid_cells.set_stroke(color=WHITE, width=0.65, opacity=0.35)
        large_tiles = self.make_image_tiles("dog.jpg", image_area, rows=rows, cols=cols)
        large_tiles.set_opacity(0)

        input_group = Group(image_area, dog_image, grid_cells)

        input_label = Tex(r"\texttt{dog.jpg}", font_size=24, color=GREY_B)
        input_label.next_to(input_group, DOWN, buff=0.18)
        input_stack = Group(input_group, input_label)

        feature_rows = 3
        feature_cols = 3
        feature_values = self.sample_feature_map("dog.jpg", feature_rows, feature_cols)
        feature_matrix = DecimalMatrix(
            feature_values,
            v_buff=0.7,
            h_buff=0.95,
            bracket_h_buff=0.08,
            bracket_v_buff=0.08,
            element_to_mobject_config={"num_decimal_places": 1},
            bracket_config={"stroke_width": 1.2, "color": WHITE},
        )
        feature_matrix.scale(0.5)
        for entry, value in zip(feature_matrix.get_entries(), feature_values.flatten()):
            entry.set_color(interpolate_color(GREY_B, YELLOW, float(value)))
        tile_blocks = self.group_tiles_into_blocks(
            large_tiles,
            src_rows=rows,
            src_cols=cols,
            out_rows=feature_rows,
            out_cols=feature_cols,
        )

        function_tex = MathTex("f(x)", color=BLUE)
        function_box = SurroundingRectangle(
            function_tex,
            color=BLUE,
            buff=0.25,
            corner_radius=0.18,
        )
        function_group = VGroup(function_tex, function_box)

        y_hat_header, y_hat_matrix = self.make_probability_column(
            header="prediction",
            values=["0.68", "0.32"],
            value_colors=[GREEN_B, RED_B],
        )
        gt_header, gt_matrix = self.make_probability_column(
            header="ground truth",
            values=["1", "0"],
            value_colors=[BLUE_B, GREY_B],
        )

        output_group = VGroup(y_hat_matrix, gt_matrix).arrange(
            RIGHT, buff=0.82, aligned_edge=UP
        )
        output_headers = VGroup(y_hat_header, gt_header)
        prediction_values = VGroup(*y_hat_matrix.get_entries())
        ground_truth_values = VGroup(*gt_matrix.get_entries())
        class_labels = VGroup(
            Tex(r"\text{dog}", font_size=24, color=GREEN_B),
            Tex(r"\text{cat}", font_size=24, color=RED_B),
        )

        pipeline_y = 0.78
        function_group.move_to(UP * pipeline_y)
        feature_matrix.next_to(function_group, LEFT, buff=0.72)
        feature_matrix.set_y(function_group.get_center()[1])
        input_group.next_to(feature_matrix, LEFT, buff=0.78)
        input_group.set_y(function_group.get_center()[1])
        input_label.next_to(input_group, DOWN, buff=0.18)
        output_group.next_to(function_group, RIGHT, buff=0.9)
        output_group.set_y(function_group.get_center()[1])
        y_hat_header.next_to(y_hat_matrix, UP, buff=0.16)
        gt_header.next_to(gt_matrix, UP, buff=0.16)
        class_labels[0].next_to(gt_matrix.get_entries()[0], RIGHT, buff=0.55)
        class_labels[1].next_to(gt_matrix.get_entries()[1], RIGHT, buff=0.55)

        arrow_1 = self.make_horizontal_arrow(input_group, feature_matrix)
        arrow_2 = Arrow(
            feature_matrix.get_right() + RIGHT * 0.16,
            function_group.get_left() + LEFT * 0.16,
            buff=0,
            stroke_width=2.4,
            max_tip_length_to_length_ratio=0.16,
        )
        arrow_3 = self.make_horizontal_arrow(function_group, output_group)

        loss_eq = MathTex(
            r"\mathcal{L}(\hat{y}, y)",
            "=",
            r"-\sum_{i=1}^{2} y_i \log \hat{y}_i",
        ).scale(0.78)
        grad_eq = MathTex(r"\nabla_{\theta} \mathcal{L}").scale(0.86)
        update_eq = MathTex(
            r"\theta \leftarrow \theta - \eta \nabla_{\theta} \mathcal{L}"
        ).scale(0.76)

        loss_eq.next_to(output_group, DOWN, buff=0.72)
        loss_eq.set_x(output_group.get_center()[0])
        grad_eq.next_to(loss_eq, DOWN, buff=0.72)
        grad_eq.set_x(function_group.get_center()[0])
        update_eq.next_to(grad_eq, DOWN, buff=0.8)
        update_eq.set_x(function_group.get_center()[0])
        VGroup(loss_eq, grad_eq, update_eq).shift(UP * 0.18)

        grad_box = SurroundingRectangle(
            grad_eq,
            color=YELLOW,
            buff=0.12,
            corner_radius=0.12,
            stroke_width=1.4,
        )
        grad_caption = Tex(r"\text{compute gradient}", font_size=18, color=GREY_B)
        grad_caption.next_to(grad_box, UP, buff=0.14)
        grad_caption.set_x(grad_eq.get_center()[0])

        update_box = SurroundingRectangle(
            update_eq,
            color=BLUE_B,
            buff=0.12,
            corner_radius=0.12,
            stroke_width=1.4,
        )
        update_caption = Tex(r"\text{update model parameters}", font_size=18, color=GREY_B)
        update_caption.next_to(update_box, UP, buff=0.14)
        update_caption.set_x(update_eq.get_center()[0])

        self.play(Write(title_group), run_time=0.9)
        self.play(FadeIn(dog_image), FadeIn(input_label), run_time=0.8)
        self.play(
            LaggedStart(*[Create(cell) for cell in grid_cells], lag_ratio=0.012),
            run_time=0.95,
        )
        self.play(
            FadeIn(large_tiles),
            dog_image.animate.set_opacity(0.18),
            run_time=0.45,
        )

        self.play(
            Create(arrow_1),
            FadeIn(feature_matrix.get_brackets()),
            LaggedStart(
                *[
                    TransformFromCopy(block, entry, path_arc=-0.08)
                    for block, entry in zip(tile_blocks, feature_matrix.get_entries())
                ],
                lag_ratio=0.08,
            ),
            run_time=1.05,
        )
        self.play(
            FadeOut(large_tiles),
            dog_image.animate.set_opacity(1.0),
            run_time=0.35,
        )
        self.play(FadeIn(function_group, shift=UP * 0.08), run_time=0.45)
        self.play(GrowArrow(arrow_2), run_time=0.35)
        self.play(
            ShowPassingFlash(arrow_2.copy().set_color(YELLOW).set_stroke(width=3.2)),
            run_time=0.6,
        )

        self.play(Create(arrow_3), run_time=0.45)
        self.play(
            FadeIn(output_group, shift=RIGHT * 0.08),
            FadeIn(output_headers, shift=RIGHT * 0.08),
            FadeIn(class_labels, shift=RIGHT * 0.05),
            run_time=0.85,
        )

        self.play(Write(loss_eq), run_time=1.0)
        self.play(FadeIn(grad_eq, shift=UP * 0.08), Write(update_eq), run_time=0.95)
        self.play(
            Indicate(prediction_values, color=YELLOW),
            Indicate(ground_truth_values, color=YELLOW),
            Indicate(loss_eq, color=YELLOW),
            run_time=0.9,
        )
        self.play(
            Create(grad_box),
            FadeIn(grad_caption, shift=RIGHT * 0.05),
            Create(update_box),
            FadeIn(update_caption, shift=RIGHT * 0.05),
            run_time=0.9,
        )
        self.wait(0.8)

        rnn_title = Tex(r"\textit{Apply to our problem}", font_size=36)
        rnn_title.move_to(title)
        rnn_subtitle = MathTex(r"\mathrm{RNN}", color=WHITE).scale(0.95)
        rnn_subtitle.move_to(subtitle)

        handwritten = self.load_symbol("x2.svg", height=1.55)
        handwritten.move_to(input_group.get_center())

        point_list = self.make_point_list()
        point_list.scale(0.78)
        point_list.move_to(feature_matrix.get_center())

        rnn_tex = MathTex("RNN", color=GREEN)
        rnn_box = SurroundingRectangle(
            rnn_tex,
            color=GREEN,
            buff=0.25,
            corner_radius=0.18,
        )
        rnn_function_group = VGroup(rnn_tex, rnn_box)
        rnn_function_group.move_to(function_group)

        pred_sequence = self.make_sequence_matrix(r"\mathrm{Right}")
        gt_sequence = self.make_sequence_matrix(r"\mathrm{Sup}")
        rnn_output_group = VGroup(pred_sequence, gt_sequence).arrange(
            RIGHT, buff=0.82, aligned_edge=UP
        )
        rnn_output_group.move_to(output_group.get_center() + RIGHT * 0.18)
        pred_sequence.set_y(output_group.get_center()[1])
        gt_sequence.set_y(output_group.get_center()[1])
        rnn_prediction_values = VGroup(*pred_sequence.get_entries())
        rnn_ground_truth_values = VGroup(*gt_sequence.get_entries())

        rnn_pred_header = Tex(r"\text{prediction}", font_size=22, color=GREY_B)
        rnn_gt_header = Tex(r"\text{ground truth}", font_size=22, color=GREY_B)
        rnn_pred_header.next_to(pred_sequence, UP, buff=0.16)
        rnn_gt_header.next_to(gt_sequence, UP, buff=0.16)

        rnn_arrow_1 = self.make_horizontal_arrow(handwritten, point_list)
        rnn_arrow_2 = Arrow(
            point_list.get_right() + RIGHT * 0.16,
            rnn_function_group.get_left() + LEFT * 0.16,
            buff=0,
            stroke_width=2.4,
            max_tip_length_to_length_ratio=0.16,
        )
        rnn_arrow_3 = self.make_horizontal_arrow(rnn_function_group, rnn_output_group)

        ctc_loss = MathTex(
            r"\mathcal{L}(\hat{y}, y)",
            "=",
            r"\mathrm{CTCLoss}(\hat{y}, y)",
        ).scale(0.78)
        ctc_loss.move_to(loss_eq)

        self.play(
            TransformMatchingShapes(title, rnn_title, path_arc=PI / 12),
            Transform(subtitle, rnn_subtitle),
            FadeOut(input_label),
            FadeOut(class_labels),
            FadeOut(input_group),
            FadeIn(handwritten, shift=RIGHT * 0.08),
            FadeTransform(feature_matrix, point_list),
            Transform(function_group, rnn_function_group),
            FadeTransform(y_hat_matrix, pred_sequence),
            FadeTransform(gt_matrix, gt_sequence),
            Transform(y_hat_header, rnn_pred_header),
            Transform(gt_header, rnn_gt_header),
            TransformMatchingTex(loss_eq, ctc_loss, transform_mismatches=True),
            Transform(arrow_1, rnn_arrow_1),
            Transform(arrow_2, rnn_arrow_2),
            Transform(arrow_3, rnn_arrow_3),
            run_time=1.5,
        )
        loss_eq = ctc_loss
        self.play(
            Indicate(rnn_prediction_values, color=YELLOW),
            Indicate(rnn_ground_truth_values, color=YELLOW),
            Indicate(loss_eq, color=YELLOW),
            run_time=0.9,
        )
        self.wait(2)
