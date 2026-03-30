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

class ProblemStatement2(Scene):
    pass