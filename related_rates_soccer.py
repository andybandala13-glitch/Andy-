from manim import *
import numpy as np

class RelatedRatesSoccer(Scene):
    def construct(self):

        # Initial values
        x_val = ValueTracker(40)
        y_val = ValueTracker(30)

        # Corner point (fixed)
        corner = LEFT * 3 + DOWN * 2

        # Ball position (moves horizontally)
        ball = always_redraw(lambda:
            Dot(point=corner + RIGHT * (x_val.get_value() / 10))
        )

        # Defender position (moves vertically)
        defender = always_redraw(lambda:
            Dot(point=corner + UP * (y_val.get_value() / 10))
        )

        # Triangle sides
        line_x = always_redraw(lambda:
            Line(corner, ball.get_center(), color=BLUE)
        )

        line_y = always_redraw(lambda:
            Line(corner, defender.get_center(), color=GREEN)
        )

        line_z = always_redraw(lambda:
            Line(ball.get_center(), defender.get_center(), color=RED)
        )

        # Labels
        label_x = always_redraw(lambda:
            MathTex("x").next_to(line_x, DOWN)
        )

        label_y = always_redraw(lambda:
            MathTex("y").next_to(line_y, LEFT)
        )

        label_z = always_redraw(lambda:
            MathTex("z").next_to(line_z, RIGHT)
        )

        # Equation
        equation = MathTex("x^2 + y^2 = z^2").to_edge(UP)

        # Rates text
        dx_text = MathTex(r"\frac{dx}{dt} = -8 \text{ m/s}")
        dy_text = MathTex(r"\frac{dy}{dt} = -6 \text{ m/s}")

        rates = VGroup(dx_text, dy_text).arrange(DOWN).to_edge(RIGHT)

        # Add objects
        self.play(Write(equation))
        self.play(FadeIn(ball), FadeIn(defender))
        self.play(Create(line_x), Create(line_y), Create(line_z))
        self.play(Write(label_x), Write(label_y), Write(label_z))
        self.play(Write(rates))

        self.wait()

        # Animate changing distances
        self.play(
            x_val.animate.set_value(10),
            y_val.animate.set_value(5),
            run_time=6,
            rate_func=linear
        )

        self.wait()

        # Final rate result
        final_rate = MathTex(r"\frac{dz}{dt} = -10 \text{ m/s}")
        final_rate.set_color(RED)
        final_rate.to_edge(DOWN)

        self.play(Write(final_rate))

        self.wait(2)
