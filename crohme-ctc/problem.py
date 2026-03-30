from pathlib import Path

from manim import *


class ProblemStatement(Scene):
    def construct(self):
        # f(x) in the middle
        function_tex = MathTex("f(x)")
        function_tex.set_color(BLUE)
        box = SurroundingRectangle(
            function_tex, color=BLUE, buff=0.25, corner_radius=0.2
        )  # round edges

        function_group = VGroup(function_tex, box)
        function_group.move_to(ORIGIN)

        # list of list [[p1, p2, ...], [p1, p2, ...], ...] with brackets on left
        text = [
            ["p1", "p2", "p3"],
            ["p4", "p5", "p6"],
            ["p7", "p8", "p9"],
        ]
        text_group = VGroup()
        for row in text:
            row_tex = MathTex(*row)
            row_tex.arrange(RIGHT, buff=0.5)
            text_group.add(row_tex)
        text_group.arrange(DOWN, buff=0.5)

        # add brackets around the entire group
        left_bracket = MathTex("[")
        right_bracket = MathTex("]")
        left_bracket.scale(5)
        right_bracket.scale(5)
        left_bracket.next_to(text_group, LEFT, buff=0.1)
        right_bracket.next_to(text_group, RIGHT, buff=0.1)

        text_group = VGroup(left_bracket, text_group, right_bracket)
        text_group.next_to(function_group, LEFT, buff=2)

        # make text_group smaller
        text_group.scale(0.5)

        # the original input should stay still
        text_group_copy = text_group.copy()


        # Create second text group with 4 rows and 2 columns
        text2 = [
            ["p1", "p2"],
            ["p3", "p4"],
            ["p5", "p6"],
            ["p7", "p8"],
        ]
        text_group2 = VGroup()
        for row in text2:
            row_tex = MathTex(*row)
            row_tex.arrange(RIGHT, buff=0.5)
            text_group2.add(row_tex)
        text_group2.arrange(DOWN, buff=0.5)

        left_bracket2 = MathTex("[")
        right_bracket2 = MathTex("]")
        left_bracket2.scale(5)
        right_bracket2.scale(5)
        left_bracket2.next_to(text_group2, LEFT, buff=0.1)
        right_bracket2.next_to(text_group2, RIGHT, buff=0.1)

        text_group2 = VGroup(left_bracket2, text_group2, right_bracket2)
        text_group2.scale(0.5)
        text_group2.move_to(text_group.get_center())

        # Create third text group with 2 rows and 4 columns
        text3 = [
            ["p1", "p2", "p3", "p4"],
            ["p5", "p6", "p7", "p8"],
        ]
        text_group3 = VGroup()
        for row in text3:
            row_tex = MathTex(*row)
            row_tex.arrange(RIGHT, buff=0.5)
            text_group3.add(row_tex)
        text_group3.arrange(DOWN, buff=0.5)

        left_bracket3 = MathTex("[")
        right_bracket3 = MathTex("]")
        left_bracket3.scale(4)
        right_bracket3.scale(4)
        left_bracket3.next_to(text_group3, LEFT, buff=0.1)
        right_bracket3.next_to(text_group3, RIGHT, buff=0.1)

        text_group3 = VGroup(left_bracket3, text_group3, right_bracket3)
        text_group3.scale(0.5)
        text_group3.move_to(text_group.get_center())

        # Create fourth text group with 1 row and 6 columns
        text4 = [["p1", "p2", "p3", "p4", "p5", "p6"]]
        text_group4 = VGroup()
        for row in text4:
            row_tex = MathTex(*row)
            row_tex.arrange(RIGHT, buff=0.5)
            text_group4.add(row_tex)

        left_bracket4 = MathTex("[")
        right_bracket4 = MathTex("]")
        left_bracket4.scale(2)
        right_bracket4.scale(2)
        left_bracket4.next_to(text_group4, LEFT, buff=0.1)
        right_bracket4.next_to(text_group4, RIGHT, buff=0.1)

        text_group4 = VGroup(left_bracket4, text_group4, right_bracket4)
        text_group4.scale(0.5)
        text_group4.move_to(text_group.get_center())

        # make the input text group transform into the function and output the latex result
        output_tex = MathTex("x^2")
        output_tex.set_color(WHITE)
        output_tex.next_to(function_group, RIGHT, buff=3)
        
        output_tex2 = MathTex("e^{i\\pi} + 1 = 0")
        output_tex2.set_color(WHITE)
        output_tex2.next_to(function_group, RIGHT, buff=3)
        
        output_tex3 = MathTex("E = mc^2")
        output_tex3.set_color(WHITE)
        output_tex3.next_to(function_group, RIGHT, buff=3)
        
        output_tex4 = MathTex("\\frac{1}{2}mv^2")
        output_tex4.set_color(WHITE)
        output_tex4.next_to(function_group, RIGHT, buff=3)

        # animate
        self.play(Write(function_group))
        self.wait(1)
        self.play(Write(text_group))
        self.wait(2)

        # copy input text group and transform it into the output
        self.play(Transform(text_group_copy, output_tex))
        self.wait(2)

        # save original input text group and output tex for later
        original_text_group = text_group.copy()
        original_output_tex = output_tex.copy()


        # for each pair of input and output, create a new copy of the input and transform it into the output
        self.play(Transform(text_group, text_group2), Transform(text_group_copy, output_tex2))
        self.wait(1)
        self.play(Transform(text_group, text_group3), Transform(text_group_copy, output_tex3))
        self.wait(1)
        self.play(Transform(text_group, text_group4), Transform(text_group_copy, output_tex4))
        self.wait(1)

        # restore original input and output
        self.play(Transform(text_group, original_text_group), Transform(text_group_copy, original_output_tex))
        self.wait(2)

class TinyMLP(VGroup):
    def __init__(
        self,
        layer_sizes: tuple[int, ...] = (8, 6, 4, 2),
        neuron_radius: float = 0.11,
        layer_buff: float = 1.0,
        neuron_buff: float = 0.18,
        **kwargs,
    ):
        super().__init__(**kwargs)
        self.layer_sizes = layer_sizes
        self.neuron_radius = neuron_radius
        self.layer_buff = layer_buff
        self.neuron_buff = neuron_buff
        self.layers = VGroup()
        self.edge_groups = VGroup()
        self.output_labels = VGroup()

        for size in layer_sizes:
            layer = VGroup(
                *[
                    Circle(
                        radius=neuron_radius,
                        stroke_color=GREY_B,
                        stroke_width=1.5,
                        fill_color=BLUE_E,
                        fill_opacity=0.05,
                    )
                    for _ in range(size)
                ]
            )
            layer.arrange(DOWN, buff=neuron_buff)
            self.layers.add(layer)

        self.layers.arrange(RIGHT, buff=layer_buff)

        for left_layer, right_layer in zip(self.layers[:-1], self.layers[1:]):
            edges = VGroup()
            for left_neuron in left_layer:
                for right_neuron in right_layer:
                    edges.add(
                        Line(
                            left_neuron.get_center(),
                            right_neuron.get_center(),
                            buff=neuron_radius,
                            stroke_color=GREY_D,
                            stroke_width=1.0,
                        )
                    )
            self.edge_groups.add(edges)

        self.add(self.edge_groups, self.layers)

        for label, neuron in zip(("x", "2"), self.layers[-1]):
            output_label = MathTex(label, color=WHITE).scale(0.75)
            output_label.next_to(neuron, RIGHT, buff=0.5)
            self.output_labels.add(output_label)

    def get_activated_layer(self, layer_index: int, values: list[float] | np.ndarray) -> VGroup:
        values_array = np.array(values, dtype=float)
        layer = self.layers[layer_index].copy()
        if len(values_array) != len(layer):
            values_array = np.resize(values_array, len(layer))
        for neuron, value in zip(layer, values_array):
            neuron.set_fill(BLUE_C, opacity=0.15 + 0.75 * float(np.clip(value, 0, 1)))
            neuron.set_stroke(
                color=interpolate_color(GREY_B, YELLOW, float(np.clip(value, 0, 1))),
                width=1.5 + 1.5 * float(np.clip(value, 0, 1)),
            )
        return layer

    def get_edge_flash(self, edge_group_index: int) -> ShowPassingFlash:
        flash_edges = self.edge_groups[edge_group_index].copy()
        flash_edges.set_stroke(YELLOW, width=2.5, opacity=0.85)
        return ShowPassingFlash(flash_edges, time_width=0.35, run_time=0.6)


class CNNSegmentationDemo(Scene):
    def construct(self):
        self.build_layout()
        self.introduce_scene()
        self.classify_current_symbol(
            scores=[0.93, 0.07],
            activations=self.get_demo_activations("x"),
            highlight_color=RED,
            predicted_index=0,
        )
        self.reset_network()
        self.transform_symbol("2")
        self.classify_current_symbol(
            scores=[0.08, 0.92],
            activations=self.get_demo_activations("2"),
            highlight_color=TEAL,
            predicted_index=1,
        )
        self.reset_network()
        self.transform_symbol("x2")
        self.classify_current_symbol(
            scores=[0.52, 0.48],
            activations=self.get_demo_activations("x2"),
            highlight_color=BLUE_B,
            predicted_index=None,
        )

    def build_layout(self):
        self.title = Text("How about CNN?", font_size=34)
        self.title.to_edge(UP, buff=0.3)

        self.symbol_anchor = LEFT * 4.45 + UP * 0.1
        self.symbol_height = 2.2
        self.symbol_variants = {
            name: self.load_symbol(f"{name}.svg")
            for name in ("x", "2", "x2")
        }
        self.current_symbol_name = "x"
        self.current_symbol = self.symbol_variants[self.current_symbol_name].copy()

        grid_side = max(
            max(symbol.width, symbol.height)
            for symbol in self.symbol_variants.values()
        ) + 0.55
        grid_frame = RoundedRectangle(
            width=grid_side,
            height=grid_side,
            color=GREY_B,
            corner_radius=0.08,
            stroke_width=1.0,
        )
        grid_frame.move_to(self.symbol_anchor)
        self.grid_frame = grid_frame
        self.grid_cells = self.create_grid_cells(grid_frame, rows=8, cols=8)

        self.network = TinyMLP(layer_sizes=(10, 8, 6, 2), layer_buff=0.92, neuron_buff=0.17)
        self.network.scale(1.08)
        self.network.move_to(RIGHT * 0.2 + DOWN * 0.05)
        self.base_layers = [layer.copy() for layer in self.network.layers]
        self.output_labels_visible = False

        self.class_title = Text("Classes", font_size=24)

        self.score_trackers = [ValueTracker(0.0), ValueTracker(0.0)]
        self.class_panel = self.build_class_panel()
        self.class_title.next_to(self.class_panel, UP, buff=0.25)
        self.class_title.set_x(self.get_bar_group().get_center()[0])
        self.class_group = VGroup(self.class_title, self.class_panel)
        self.class_group.next_to(self.network, RIGHT, buff=0.55)
        self.class_group.align_to(self.network, UP)
        self.class_group.shift(DOWN * 0.08)

        self.stage_caption = self.make_stage_caption("x")
        self.stage_caption.next_to(self.grid_frame, DOWN, buff=0.3)

        self.note = Tex(
            r"Single symbols are easy. $x^2$ is much harder.",
            font_size=24,
            color=YELLOW,
        )
        self.note.to_edge(DOWN, buff=0.45)

    def load_symbol(self, filename: str) -> SVGMobject:
        svg_path = Path(__file__).resolve().parent / "assets" / filename
        symbol = SVGMobject(str(svg_path))
        symbol.set_fill(WHITE, opacity=1)
        symbol.set_stroke(WHITE, width=0.5, opacity=0.4)
        symbol.scale_to_fit_height(self.symbol_height)
        symbol.move_to(self.symbol_anchor)
        return symbol

    def make_stage_caption(self, symbol_name: str) -> Tex:
        caption_map = {
            "x": r"Single handwritten $x$",
            "2": r"Single handwritten $2$",
            "x2": r"Handwritten $x^2$",
        }
        return Tex(caption_map[symbol_name], font_size=24, color=GREY_B)

    def create_grid_cells(self, frame: SurroundingRectangle, rows: int, cols: int) -> VGroup:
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

    def cell_in_mobject_bounds(self, cell: Mobject, mobject: Mobject) -> bool:
        left = mobject.get_left()[0] - 0.05
        right = mobject.get_right()[0] + 0.05
        bottom = mobject.get_bottom()[1] - 0.05
        top = mobject.get_top()[1] + 0.05
        center = cell.get_center()
        return left <= center[0] <= right and bottom <= center[1] <= top

    def get_symbol_parts(self, symbol: Mobject) -> list[Mobject]:
        return list(symbol.submobjects) if len(symbol.submobjects) > 0 else [symbol]

    def get_active_cell_indices(self, symbol: Mobject) -> set[int]:
        parts = self.get_symbol_parts(symbol)
        return {
            index
            for index, cell in enumerate(self.grid_cells)
            if any(self.cell_in_mobject_bounds(cell, part) for part in parts)
        }

    def get_grid_activity_overlay(self, symbol: Mobject, active_color: ManimColor) -> VGroup:
        active_indices = self.get_active_cell_indices(symbol)
        overlay = self.grid_cells.copy()
        for index, cell in enumerate(overlay):
            cell.set_fill(active_color, opacity=0.12)
            cell.set_stroke(active_color, width=1.0, opacity=0.45)
            if index in active_indices:
                cell.set_fill(active_color, opacity=0.26)
                cell.set_stroke(active_color, width=1.2, opacity=0.9)
        return overlay

    def build_class_panel(self) -> VGroup:
        rows = VGroup()
        row_specs = [("x", 0), ("2", 1)]
        for label_text, index in row_specs:
            label = MathTex(label_text, color=WHITE).scale(0.85)
            track = RoundedRectangle(
                width=1.9,
                height=0.24,
                corner_radius=0.08,
                stroke_color=GREY_C,
                stroke_width=1.2,
                fill_opacity=0,
            )
            label.set_stroke(WHITE, width=1.2, opacity=0.9)
            track.set_z_index(0)
            fill = always_redraw(
                lambda track=track, index=index: self.get_bar_fill(track, self.score_trackers[index].get_value())
            )
            fill.set_z_index(1)
            value = DecimalNumber(
                0,
                num_decimal_places=2,
                color=WHITE,
                font_size=22,
            )
            value.add_updater(
                lambda m, index=index, track=track: m.set_value(self.score_trackers[index].get_value()).next_to(
                    track, RIGHT, buff=0.16
                )
            )
            label.set_z_index(3)
            value.set_z_index(3)
            row = VGroup(label, track, fill, value)
            label.move_to(ORIGIN)
            track.next_to(label, RIGHT, buff=0.35)
            rows.add(row)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        return rows

    def get_bar_fill(self, track: RoundedRectangle, value: float) -> Mobject:
        width = track.width * max(0.0, min(1.0, value))
        if width <= 0.0001:
            return VectorizedPoint(track.get_left())
        fill = RoundedRectangle(
            width=width,
            height=track.height,
            corner_radius=0.08,
            stroke_width=0,
            fill_color=WHITE,
            fill_opacity=0.55,
        )
        fill.move_to(track.get_left() + RIGHT * (width / 2))
        return fill

    def get_bar_group(self) -> VGroup:
        return VGroup(*[row[1] for row in self.class_panel])

    def introduce_scene(self):
        self.add(self.title)
        self.play(FadeIn(self.current_symbol, shift=RIGHT * 0.2), Write(self.stage_caption), run_time=0.8)
        self.play(Create(self.grid_frame), FadeIn(self.grid_cells), run_time=0.9)
        self.play(
            AnimationGroup(
                LaggedStart(
                    *[Create(edge_group) for edge_group in self.network.edge_groups],
                    lag_ratio=0.18,
                ),
                LaggedStart(
                    *[FadeIn(layer, shift=RIGHT * 0.08) for layer in self.network.layers],
                    lag_ratio=0.15,
                ),
                lag_ratio=0.0,
            ),
            FadeIn(self.class_group, shift=LEFT * 0.15),
            run_time=1.2,
        )

    def get_demo_activations(self, symbol_name: str) -> list[list[float]]:
        activations = {
            "x": [
                [0.96, 0.88, 0.79, 0.66, 0.52, 0.33, 0.22, 0.14, 0.07, 0.03],
                [0.91, 0.78, 0.62, 0.45, 0.30, 0.21, 0.11, 0.05],
                [0.89, 0.55, 0.28, 0.16, 0.09, 0.04],
                [0.93, 0.07],
            ],
            "2": [
                [0.08, 0.14, 0.23, 0.34, 0.51, 0.66, 0.78, 0.86, 0.94, 0.74],
                [0.12, 0.26, 0.41, 0.60, 0.74, 0.83, 0.91, 0.68],
                [0.10, 0.28, 0.49, 0.73, 0.88, 0.95],
                [0.08, 0.92],
            ],
            "x2": [
                [0.93, 0.84, 0.76, 0.70, 0.58, 0.47, 0.39, 0.31, 0.20, 0.12],
                [0.86, 0.74, 0.67, 0.59, 0.52, 0.46, 0.38, 0.24],
                [0.72, 0.63, 0.55, 0.48, 0.41, 0.34],
                [0.52, 0.48],
            ],
        }
        return activations[symbol_name]

    def pulse_full_grid_to_network(self, overlay: VGroup, color: ManimColor):
        input_grid = VGroup(self.grid_frame.copy(), overlay.copy())
        input_grid.set_z_index(4)
        target = self.network.layers[0].copy()
        target.set_stroke(WHITE, width=2.0, opacity=0.9)
        target.set_fill(WHITE, opacity=0.12)
        return TransformFromCopy(input_grid, target)

    def classify_current_symbol(
        self,
        scores: list[float],
        activations: list[list[float]],
        highlight_color: ManimColor,
        predicted_index: int | None,
    ):
        highlighted = self.get_grid_activity_overlay(self.current_symbol, highlight_color)
        frame_highlight = self.grid_frame.copy()
        frame_highlight.set_stroke(highlight_color, width=2.0)
        self.play(
            FadeIn(highlighted),
            Create(frame_highlight),
            self.pulse_full_grid_to_network(highlighted, highlight_color),
            run_time=0.9,
        )

        for layer_index, layer_values in enumerate(activations):
            target_layer = self.network.get_activated_layer(layer_index, layer_values)
            animations = [Transform(self.network.layers[layer_index], target_layer)]
            if layer_index > 0:
                animations.append(self.network.get_edge_flash(layer_index - 1))
            self.play(*animations, run_time=0.55)

        output_anims = [
            self.score_trackers[0].animate.set_value(scores[0]),
            self.score_trackers[1].animate.set_value(scores[1]),
        ]
        if not self.output_labels_visible:
            self.add(self.network.output_labels)
            output_anims.append(FadeIn(self.network.output_labels))
            self.output_labels_visible = True
        self.play(*output_anims, run_time=0.6)
        self.play(FadeOut(highlighted), FadeOut(frame_highlight), run_time=0.35)
        self.wait(0.4)

    def reset_network(self):
        self.play(
            *[
                Transform(layer, base_layer.copy())
                for layer, base_layer in zip(self.network.layers, self.base_layers)
            ],
            self.score_trackers[0].animate.set_value(0.0),
            self.score_trackers[1].animate.set_value(0.0),
            run_time=0.45,
        )

    def transform_symbol(self, next_symbol_name: str):
        next_symbol = self.symbol_variants[next_symbol_name].copy()
        next_caption = self.make_stage_caption(next_symbol_name)
        next_caption.move_to(self.stage_caption)
        self.play(
            Transform(self.current_symbol, next_symbol),
            Transform(self.stage_caption, next_caption),
            run_time=0.9,
        )
        self.current_symbol_name = next_symbol_name

class SolutionRNN(Scene):
    def construct(self):
        # f(x) in the middle
        function_tex = MathTex("f(x)")
        function_tex.set_color(BLUE)
        box = SurroundingRectangle(
            function_tex, color=BLUE, buff=0.25, corner_radius=0.2
        )  # round edges

        function_group = VGroup(function_tex, box)
        function_group.move_to(ORIGIN)

        function_tex_CNN = MathTex("CNN")
        function_tex_CNN.set_color(RED)
        
        

        function_tex = MathTex("CNN")
        function_tex.set_color(RED)
        cnn_box = SurroundingRectangle(
            function_tex, color=RED, buff=0.25, corner_radius=0.2
        )  # round edges

        cnn_group = VGroup(function_tex, cnn_box)
        cnn_group.move_to(ORIGIN)

        function_tex_RNN = MathTex("RNN")
        function_tex_RNN.set_color(GREEN)
        rnn_box = SurroundingRectangle(
            function_tex_RNN, color=GREEN, buff=0.25, corner_radius=0.2
        )  # round edges

        rnn_group = VGroup(function_tex_RNN, rnn_box)
        rnn_group.move_to(ORIGIN)
        
        # list of points inside white square boxes
        boxed_points = VGroup()
        for label in ("p_1", "p_2", "p_3"):
            point_tex = MathTex(label, color=WHITE)
            point_box = Square(side_length=0.72, color=WHITE, stroke_width=2)
            point_tex.move_to(point_box.get_center())
            boxed_points.add(VGroup(point_box, point_tex))
        boxed_points.arrange(RIGHT, buff=0.22)

        dots = MathTex("\\cdots", color=WHITE)
        dots.next_to(boxed_points, RIGHT, buff=0.35)
        point_list = VGroup(boxed_points, dots)

        equations = [
            ("x", "^2"),
            ("E", "=", "mc^2"),
            ("\\frac{1}{2}", "m", "v^2"),
            ("e^{i\\pi}", "+", "1", "=", "0"),
        ]
        part_maps = [
            [(0,), (1,), (), ()],
            [(0,), (1,), (2,), ()],
            [(0,), (1,), (2,), ()],
            [(0,), (1,), (2,), (3, 4)],
        ]

        # move list to the left of the function group
        point_list.next_to(function_group, LEFT, buff=2)
        

        self.play(Write(function_group))
        self.wait(1)
        self.play(ReplacementTransform(function_group, cnn_group))
        self.wait(2)
        self.play(ReplacementTransform(cnn_group, rnn_group))
        self.wait(1)

        self.play(LaggedStart(*[Create(item) for item in boxed_points], lag_ratio=0.2, run_time=1.0))
        self.play(Write(dots))

        # Keep input tokens fixed; stream copies that morph directly into each equation.
        stream_tokens = [*boxed_points, dots]
        current_output = None
        for run_index, (eq_parts, output_part_indices) in enumerate(zip(equations, part_maps)):
            output_tex = MathTex(*eq_parts, color=WHITE)
            output_tex.next_to(rnn_group, RIGHT, buff=2)

            if current_output is not None:
                self.play(FadeOut(current_output), run_time=0.2)

            stream_anims = []
            for token, part_indices in zip(stream_tokens, output_part_indices):
                if len(part_indices) == 0:
                    continue
                stream_anims.append(
                    AnimationGroup(
                        *[TransformFromCopy(token, output_tex[i]) for i in part_indices],
                        lag_ratio=0.1,
                    )
                )
            self.play(
                LaggedStart(*stream_anims, lag_ratio=0.2),
                run_time=1.5,
            )
            current_output = output_tex
            if run_index < len(equations) - 1:
                self.wait(1.5)

        # Hold on the final result, then clear the stage and center the output.
        self.wait(2.5)
        self.play(
            FadeOut(VGroup(rnn_group, point_list)),
            current_output.animate.move_to(ORIGIN),
            run_time=1.2,
        )

        question = Tex(
            "How does machine understand this?",
            font_size=28,
            color=YELLOW,
        )
        question.next_to(current_output, DOWN, buff=0.5)
        self.play(Write(question), run_time=1.0)
        self.wait(3)
        self.play(FadeOut(question), run_time=0.6)
        
        