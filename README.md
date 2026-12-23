# Weight-Visualiser
Manim visualizer that renders a neuron's incoming weights as a green/red heatmap: see what each neuron looks for. Demonstrated on a linear MNIST classifier.

## How to use

**Requirements:** Python 3, [Manim Community](https://www.manim.community/), NumPy.
The models are pickled `Network` objects, so `network_v2.py` must be in the same folder to load them.

1. Open `main.py` and edit the two settings at the top:
   ```python
   NEURON = 1          # which neuron to visualise
   MODEL = "linear"    # "linear" or "nonlinear"
   ```
2. Run:
   ```bash
   manim -pqh main.py Frame
   ```
3. Since the scene has no animations, Manim saves a single image to
   `media/images/main/`, named after the settings (e.g. `linear_neuron1.png`),
   so earlier renders aren't overwritten. The `-p` flag opens it automatically.

Green = positive weight, red = negative weight, opacity = magnitude.

## Model Details

model_linear.pkl: Linear model for MNIST classification

Accuracy: 89%

Training and network parameters: 

layers: [784, 10] (no hidden layers)

mini_batch_size: 10

epochs: 10

eta: 3.0

lambda: 5 (regularization parameter)


model_nonlinear.pkl: Non-linear model for MNIST classification

Accuracy: 98.1%

Training and network parameters: 

layers: [784, 100, 10]

mini_batch_size = 10

epochs = 15

eta = 0.5

lmbda = 5 (regularization parameter)