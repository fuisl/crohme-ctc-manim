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
            output_label = MathTex(label, color=YELLOW).scale(0.75)
            output_label.next_to(neuron, RIGHT, buff=0.16)
            self.output_labels.add(output_label)
        self.add(self.output_labels)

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
        self.introduce_equation()
        self.run_full_pass()
        self.show_ambiguity()

    def build_layout(self):
        self.title = Text("Segmenting Handwritten x^2", font_size=34)
        self.title.to_edge(UP, buff=0.3)

        svg_path = Path(__file__).resolve().parent / "assets" / "x2.svg"
        equation_svg = SVGMobject(str(svg_path))
        equation_svg.set_fill(WHITE, opacity=1)
        equation_svg.set_stroke(WHITE, width=0.5, opacity=0.4)
        equation_svg.scale_to_fit_height(2.2)
        equation_svg.to_edge(LEFT, buff=1.0).shift(UP * 0.1)

        self.x_glyph = equation_svg[0]
        self.two_glyph = equation_svg[1]
        self.equation_svg = equation_svg

        grid_side = max(equation_svg.width, equation_svg.height) + 0.55
        grid_frame = RoundedRectangle(
            width=grid_side,
            height=grid_side,
            color=GREY_B,
            corner_radius=0.08,
            stroke_width=1.0,
        )
        grid_frame.move_to(equation_svg)
        self.grid_frame = grid_frame
        self.grid_cells = self.create_grid_cells(grid_frame, rows=8, cols=8)
        self.active_cell_indices = {
            index
            for index, cell in enumerate(self.grid_cells)
            if self.cell_in_glyph_bounds(cell, self.x_glyph)
            or self.cell_in_glyph_bounds(cell, self.two_glyph)
        }

        self.network = TinyMLP(layer_sizes=(10, 8, 6, 2), layer_buff=0.92, neuron_buff=0.17)
        self.network.scale(1.08)
        self.network.move_to(RIGHT * 0.2 + DOWN * 0.05)

        self.class_title = Text("Classes", font_size=24)

        self.score_trackers = [ValueTracker(0.5), ValueTracker(0.5)]
        self.class_panel = self.build_class_panel()
        self.class_group = VGroup(self.class_title, self.class_panel)
        self.class_group.arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        self.class_group.next_to(self.network, RIGHT, buff=0.75)
        self.class_group.align_to(self.network, UP)
        self.class_group.shift(DOWN * 0.1)

        self.note = Text("Ambiguous handwriting: x or 2?", font_size=24, color=YELLOW)
        self.note.to_edge(DOWN, buff=0.45)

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

    def cell_in_glyph_bounds(self, cell: Mobject, glyph: Mobject) -> bool:
        left = glyph.get_left()[0] - 0.05
        right = glyph.get_right()[0] + 0.05
        bottom = glyph.get_bottom()[1] - 0.05
        top = glyph.get_top()[1] + 0.05
        center = cell.get_center()
        return left <= center[0] <= right and bottom <= center[1] <= top

    def get_grid_activity_overlay(self) -> VGroup:
        overlay = self.grid_cells.copy()
        for index, cell in enumerate(overlay):
            if index in self.active_cell_indices:
                cell.set_fill(BLUE_C, opacity=0.3)
                cell.set_stroke(BLUE_B, width=1.0, opacity=0.9)
            else:
                cell.set_fill(BLUE_E, opacity=0.04)
                cell.set_stroke(GREY_D, width=0.8, opacity=0.45)
        return overlay

    def build_class_panel(self) -> VGroup:
        rows = VGroup()
        row_specs = [("x", RED, 0), ("2", TEAL, 1)]
        for label_text, color, index in row_specs:
            label = MathTex(label_text, color=color)
            track = RoundedRectangle(
                width=1.75,
                height=0.22,
                corner_radius=0.08,
                stroke_color=GREY_C,
                stroke_width=1.2,
                fill_opacity=0,
            )
            fill = always_redraw(
                lambda track=track, color=color, index=index: Rectangle(
                    width=max(0.04, track.width * self.score_trackers[index].get_value()),
                    height=track.height,
                    stroke_width=0,
                    fill_color=color,
                    fill_opacity=0.85,
                ).move_to(
                    track.get_left()
                    + RIGHT * (max(0.04, track.width * self.score_trackers[index].get_value()) / 2)
                )
            )
            value = always_redraw(
                lambda color=color, index=index, track=track: DecimalNumber(
                    self.score_trackers[index].get_value(),
                    num_decimal_places=2,
                    color=color,
                    font_size=22,
                ).next_to(track, RIGHT, buff=0.16)
            )
            row = VGroup(label, track, fill, value)
            label.move_to(ORIGIN)
            track.next_to(label, RIGHT, buff=0.22)
            rows.add(row)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        return rows

    def introduce_equation(self):
        self.add(self.title)
        self.play(FadeIn(self.equation_svg, shift=RIGHT * 0.2), run_time=0.8)
        self.play(Create(self.grid_frame), FadeIn(self.grid_cells), run_time=0.9)
        self.play(FadeIn(self.network, lag_ratio=0.1), FadeIn(self.class_group), run_time=0.8)

    def get_demo_activations(self) -> list[list[float]]:
        return [
            [0.93, 0.84, 0.76, 0.70, 0.58, 0.47, 0.39, 0.31, 0.20, 0.12],
            [0.86, 0.74, 0.67, 0.59, 0.52, 0.46, 0.38, 0.24],
            [0.72, 0.63, 0.55, 0.48, 0.41, 0.34],
            [0.52, 0.48],
        ]

    def pulse_full_grid_to_network(self, overlay: VGroup):
        token = RoundedRectangle(
            width=0.78,
            height=0.78,
            corner_radius=0.08,
            stroke_color=BLUE_B,
            stroke_width=2,
            fill_color=BLUE_E,
            fill_opacity=0.35,
        )
        token.move_to(self.network.layers[0].get_left() + LEFT * 0.65)
        return TransformFromCopy(VGroup(self.equation_svg, self.grid_frame, overlay), token)

    def run_full_pass(self):
        highlighted = self.get_grid_activity_overlay()
        frame_highlight = self.grid_frame.copy()
        frame_highlight.set_stroke(BLUE_B, width=2.0)
        self.play(
            FadeIn(highlighted),
            Create(frame_highlight),
            self.pulse_full_grid_to_network(highlighted),
            run_time=0.9,
        )

        activations = self.get_demo_activations()
        for layer_index, layer_values in enumerate(activations):
            target_layer = self.network.get_activated_layer(layer_index, layer_values)
            animations = [Transform(self.network.layers[layer_index], target_layer)]
            if layer_index > 0:
                animations.append(self.network.get_edge_flash(layer_index - 1))
            self.play(*animations, run_time=0.55)

        self.play(
            self.score_trackers[0].animate.set_value(0.52),
            self.score_trackers[1].animate.set_value(0.48),
            Indicate(self.network.output_labels[0], color=RED, scale_factor=1.1),
            Indicate(self.network.output_labels[1], color=TEAL, scale_factor=1.1),
            run_time=0.6,
        )
        self.play(FadeOut(highlighted), FadeOut(frame_highlight), run_time=0.35)

    def show_ambiguity(self):
        self.play(
            self.score_trackers[0].animate.set_value(0.50),
            self.score_trackers[1].animate.set_value(0.50),
            self.network.get_edge_flash(2),
            run_time=0.7,
        )
        self.play(Write(self.note), run_time=0.8)
        self.wait(2)
