from manim import *
import numpy as np
import pickle

def get_color(value):
    return (RED if value < 0 else GREEN)

def get_weight_table(neuron):
    with open('model_linear.pkl','rb') as f:
        mlp = pickle.load(f)
    values = mlp.weights[0][neuron]

    minimum = np.min(values)
    maximum = np.max(values)
    values=values.copy()/max(abs(minimum),abs(maximum))

    side = int(values.shape[0]**0.5)
    values = values.reshape(side,side)
    return values


class Animation(Scene):

    def grid(self,data,side_length):
        n = len(data[0])
        
        grid = VGroup() 
        for j in range(n):
            row = VGroup()
            for i in range(n):
                a = Square(side_length = side_length)
                a.set_fill(get_color(data[j][i]),opacity=abs(data[j][i])**0.5)
                a.set_stroke(width=0)
                row.add(a)
            grid.add(row.arrange(buff=0.2*side_length))
        return grid.arrange(DOWN,buff=0.2*side_length)

    def construct(self):
        neuron = 1

        side_length = 0.2
        square_grid = self.grid(get_weight_table(neuron),side_length)
        

        number = Text(f"Weights for neuron {neuron}:").scale(0.5)
        number.to_edge(UP)

        square_grid.next_to(number,DOWN,buff=0.2)

        self.add(square_grid)
        self.add(number)