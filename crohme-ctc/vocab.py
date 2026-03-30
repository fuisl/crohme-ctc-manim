from manim import *


class LatexBreakdown(Scene):
    def construct(self):
        raw_string = r"e^{i\pi} + 1 = 0"
        equation = MathTex(raw_string)

        # Render the literal LaTeX source as plain text and keep every character
        # addressable so we can highlight spans precisely.
        raw_tex = Text(
            raw_string,
            font="Courier New",
            disable_ligatures=True,
        )

        self.add(equation)
        self.wait(1)

        self.play(Transform(equation, raw_tex))
        self.remove(equation)
        self.add(raw_tex)
        self.wait(1)

        rendered_tex = MathTex(raw_string, color=GREY)
        rendered_tex.next_to(raw_tex, UP)

        self.play(FadeIn(rendered_tex, scale=0.5))
        self.wait(0.5)
        self.play(FadeOut(rendered_tex))
        self.wait(1)

        def chars(text_mobject, start, end):
            return VGroup(*text_mobject.chars[start:end])

        def build_highlight(
            text_mobject,
            spans,
            color,
            label_text,
            direction=DOWN,
            connect_all_components=False,
        ):
            def connector(start, end):
                return DashedLine(
                    start,
                    end,
                    color=color,
                    stroke_width=1.5,
                    dash_length=0.08,
                    dashed_ratio=0.5,
                )

            targets = VGroup(*[chars(text_mobject, start, end) for start, end in spans])
            boxes = VGroup(
                *[
                    SurroundingRectangle(
                        target,
                        color=color,
                        buff=0.06,
                        corner_radius=0.08,
                    )
                    for target in targets
                ]
            )
            label = Text(label_text, font_size=24, color=color)
            label.next_to(text_mobject, direction, buff=1.0)
            if connect_all_components:
                ordered_boxes = sorted(boxes, key=lambda box: box.get_center()[0])
                label_anchor = label.get_edge_center(-direction)
                edge_width = max(label.width - 0.2, 0.2)
                if len(ordered_boxes) == 1:
                    start_points = [label_anchor]
                else:
                    step = edge_width / (len(ordered_boxes) - 1)
                    start_points = [
                        label_anchor + RIGHT * (-edge_width / 2 + index * step)
                        for index in range(len(ordered_boxes))
                    ]
                lines = VGroup(
                    *[
                        connector(
                            start,
                            box.get_edge_center(direction),
                        )
                        for start, box in zip(start_points, ordered_boxes)
                    ]
                )
            else:
                lines = connector(
                    label.get_edge_center(-direction),
                    targets.get_center(),
                )
            return targets, boxes, label, lines

        def play_highlight(
            text_mobject,
            spans,
            color,
            label_text,
            direction=DOWN,
            connect_all_components=False,
        ):
            targets, boxes, label, lines = build_highlight(
                text_mobject,
                spans,
                color,
                label_text,
                direction,
                connect_all_components=connect_all_components,
            )
            self.play(
                targets.animate.set_color(color),
                Create(boxes),
                Create(lines),
                FadeIn(label, shift=direction * 0.1),
                run_time=0.65,
            )
            self.play(Indicate(targets, color=color, scale_factor=1.08), run_time=0.8)
            self.wait(0.2)
            self.play(
                FadeOut(boxes),
                FadeOut(lines),
                FadeOut(label),
                targets.animate.set_color(WHITE),
                run_time=0.3,
            )
            self.wait(0.08)

        # Raw string indexes:
        # 0:e 1:^ 2:{ 3:i 4:\ 5:p 6:i 7:} 8:  9:+ 10:  11:1 12:  13:= 14:  15:0
        symbol_spans = [
            (0, 1),
            (3, 4),
            (4, 7),
            (9, 10),
            (11, 12),
            (13, 14),
            (15, 16),
        ]

        relation_spans = [
            (1, 8),
            (9, 12),
            (13, 16),
        ]

        play_highlight(
            raw_tex,
            symbol_spans,
            BLUE,
            "symbols",
            DOWN,
            connect_all_components=True,
        )

        self.wait(0.5)

        play_highlight(raw_tex, relation_spans, ORANGE, "relations", UP)

        self.wait(0.6)

        spoken_string = r"e Sup i Right \pi NoRel + Right 1 Right = Right 0"
        spoken_tex = Text(
            spoken_string,
            font="Courier New",
            disable_ligatures=True,
        )
        spoken_tex.scale_to_fit_width(config.frame_width - 1.5)
        spoken_tex.move_to(raw_tex)

        self.play(
            TransformMatchingShapes(
                raw_tex,
                spoken_tex,
                transform_mismatches=True,
                path_arc=PI / 10,
                run_time=2.2,
            )
        )

        self.remove(raw_tex)
        self.add(spoken_tex)

        spoken_symbol_spans = [
            (0, 1),
            (6, 7),
            (14, 17),
            (24, 25),
            (32, 33),
            (40, 41),
            (48, 49),
        ]
        spoken_relation_spans = [
            (2, 5),
            (8, 13),
            (18, 23),
            (26, 31),
            (34, 39),
            (42, 47),
        ]

        symbol_targets, symbol_boxes, symbol_label, symbol_lines = build_highlight(
            spoken_tex,
            spoken_symbol_spans,
            BLUE,
            "symbols",
            UP,
            connect_all_components=True,
        )
        relation_targets, relation_boxes, relation_label, relation_lines = build_highlight(
            spoken_tex,
            spoken_relation_spans,
            ORANGE,
            "relations",
            DOWN,
            connect_all_components=True,
        )

        self.play(
            symbol_targets.animate.set_color(BLUE),
            relation_targets.animate.set_color(ORANGE),
            Create(symbol_boxes),
            Create(relation_boxes),
            Create(symbol_lines),
            Create(relation_lines),
            FadeIn(symbol_label, shift=DOWN * 0.1),
            FadeIn(relation_label, shift=UP * 0.1),
            run_time=0.9,
        )

        self.wait(0.8)

        self.play(
            FadeOut(symbol_boxes),
            FadeOut(relation_boxes),
            FadeOut(symbol_lines),
            FadeOut(relation_lines),
            FadeOut(symbol_label),
            FadeOut(relation_label),
            symbol_targets.animate.set_color(WHITE),
            relation_targets.animate.set_color(WHITE),
            run_time=0.6,
        )

        rebuilt_equation = MathTex("e", "^{i\\pi}", "+", "1", "=", "0")
        rebuilt_equation.next_to(spoken_tex, UP, buff=1.2)

        reconstruction_specs = [
            (chars(spoken_tex, 0, 1), rebuilt_equation[0], BLUE),
            (
                VGroup(
                    chars(spoken_tex, 2, 5),
                    chars(spoken_tex, 6, 7),
                    chars(spoken_tex, 8, 13),
                    chars(spoken_tex, 14, 17),
                ),
                rebuilt_equation[1],
                TEAL,
            ),
            (
                VGroup(chars(spoken_tex, 18, 23), chars(spoken_tex, 24, 25)),
                rebuilt_equation[2],
                ORANGE,
            ),
            (
                VGroup(chars(spoken_tex, 26, 31), chars(spoken_tex, 32, 33)),
                rebuilt_equation[3],
                GREEN,
            ),
            (
                VGroup(chars(spoken_tex, 34, 39), chars(spoken_tex, 40, 41)),
                rebuilt_equation[4],
                PINK,
            ),
            (
                VGroup(chars(spoken_tex, 42, 47), chars(spoken_tex, 48, 49)),
                rebuilt_equation[5],
                RED,
            ),
        ]

        for source, target, color in reconstruction_specs:
            target.set_color(color)
            self.play(
                source.animate.set_color(color),
                TransformFromCopy(source, target),
                run_time=0.55,
            )
            self.wait(0.08)

        self.wait(1)
