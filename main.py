from manim import *
import numpy as np
import pickle

linear = 'model_linear.pkl'
non_linear = 'model_nonlinear.pkl'

def get_color(value):
    return (RED if value < 0 else GREEN)

def get_weight_table(model,neuron):
    with open(model,'rb') as f:
        mlp = pickle.load(f)
    values = mlp.weights[0][neuron]

    minimum = np.min(values)
    maximum = np.max(values)
    values=values.copy()/max(abs(minimum),abs(maximum))

    side = int(values.shape[0]**0.5)
    values = values.reshape(side,side)
    return values

class Frame(Scene):
    def grid(self,data,side_length,buff_ratio = 0.2):
        n = len(data[0])
        
        grid = VGroup() 
        for j in range(n):
            row = VGroup()
            for i in range(n):
                a = Square(side_length = side_length)
                a.set_fill(get_color(data[j][i]),opacity=abs(data[j][i])**0.5)
                a.set_stroke(width=0)
                row.add(a)
            grid.add(row.arrange(buff=buff_ratio*side_length))
        return grid.arrange(DOWN,buff=buff_ratio*side_length)

    def construct(self):

        neuron = 1 # which neuron
        model = linear # switch between linear and nonlinear

        side_length = 0.2
        square_grid = self.grid(get_weight_table(model,neuron),side_length,buff_ratio=0)

        number = Text(f"Weights for neuron {neuron} ({'linear' if model == linear else 'nonlinear'}):").scale(0.5)
        number.to_edge(UP)

        square_grid.next_to(number,DOWN,buff=0.2)

        self.add(square_grid)
        self.add(number)