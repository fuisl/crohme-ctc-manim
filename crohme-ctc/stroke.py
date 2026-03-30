from manim import *  # type: ignore


class Stroke(Scene):
    def construct(self):
        # create a random, wiggling stroke (like handwriting) with math, should be 1 slope
        stroke = VMobject(color=WHITE, stroke_width=5)
        stroke.set_points_smoothly(
            [
                LEFT * 3 + UP,
                LEFT * 2 + UP * 0.5,
                LEFT + UP * 0.8,
                UP,
                RIGHT + UP * 0.5,
                RIGHT * 2 + UP * 0.2,
                RIGHT * 3 + UP,
            ]
        )
        self.play(Create(stroke), run_time=1)

        # "This is a stroke" text top of the stroke
        text = Text("This is a stroke", font_size=32, color=WHITE)
        text.next_to(stroke, UP, buff=0.5)
        self.play(Write(text), run_time=0.8)

        # self.wait(1)

        # remove the text
        self.play(FadeOut(text), run_time=0.5)

        # add a coordinate system with x-axis and y-axis, with the stroke in the middle, render x and y from -1 (use top right corner)
        axes = Axes(
            x_range=[-1, 10, 1],
            y_range=[-1, 4, 1],
            x_length=11,
            y_length=5,
            axis_config={"color": WHITE},
        )
        self.play(Create(axes), run_time=2)

        # add labels to the axes
        x_label = axes.get_x_axis_label("x")
        y_label = axes.get_y_axis_label("y")
        self.play(Write(x_label), Write(y_label), run_time=1)  # type: ignore

        # add a point on the stroke, and move it along the stroke
        dot = Dot(color=RED)
        dot.move_to(axes.c2p(*axes.p2c(stroke.get_start())))

        # include the coordinate of the point, and update it as the point moves along the stroke
        coordinates = always_redraw(
            lambda: Text(
                f"[{axes.p2c(dot.get_center())[0]:.2f}, {axes.p2c(dot.get_center())[1]:.2f}]",
                font_size=24,
            ).next_to(dot, DOWN, buff=0.5)
        )

        # make the coordniate smaller and blue
        coordinates.set_color(BLUE)
        group = VGroup(dot, coordinates)

        self.play(Create(group), run_time=0.5)

        self.wait(0.5)
        self.play(MoveAlongPath(dot, stroke), run_time=3.5)

        # group the dot and the coordinate together, then fade out the group.

        # fade out the group
        self.wait(2)
        self.play(FadeOut(group), run_time=0.5)

        # move the point to the start of the stroke, then fade it in again
        dot.move_to(axes.c2p(*axes.p2c(stroke.get_start())))
        coordinates.next_to(dot, DOWN, buff=0.5)
        # recalucate the coordinate
        coordinates.become(
            Text(
                f"[{axes.p2c(dot.get_center())[0]:.2f}, {axes.p2c(dot.get_center())[1]:.2f}]",
                font_size=24,
            ).next_to(dot, DOWN, buff=0.5)
        )

        self.play(FadeIn(group), run_time=0.5)

        self.play(MoveAlongPath(dot, stroke[0:1]), run_time=3.5)



class PolygonOnAxes(Scene):
    def get_rectangle_corners(self, bottom_left, top_right):
        return [
            (top_right[0], top_right[1]),
            (bottom_left[0], top_right[1]),
            (bottom_left[0], bottom_left[1]),
            (top_right[0], bottom_left[1]),
        ]

    def construct(self):
        ax = Axes(
            x_range=[0, 10],
            y_range=[0, 10],
            x_length=6,
            y_length=6,
            axis_config={"include_tip": False},
        )

        t = ValueTracker(5)
        k = 25

        graph = ax.plot(
            lambda x: k / x,
            color=YELLOW_D,
            x_range=[k / 10, 10.0, 0.01],
            use_smoothing=False,
        )

        def get_rectangle():
            polygon = Polygon(
                *[
                    ax.c2p(*i)
                    for i in self.get_rectangle_corners(
                        (0, 0), (t.get_value(), k / t.get_value())
                    )
                ]
            )
            polygon.stroke_width = 1
            polygon.set_fill(BLUE, opacity=0.5)
            polygon.set_stroke(YELLOW_B)
            return polygon

        polygon = always_redraw(get_rectangle)

        dot = Dot()
        dot.add_updater(lambda x: x.move_to(ax.c2p(t.get_value(), k / t.get_value())))
        dot.set_z_index(10)

        self.add(ax, graph, dot)
        self.play(Create(polygon))
        self.play(t.animate.set_value(10))
        self.play(t.animate.set_value(k / 10))
        self.play(t.animate.set_value(5))
