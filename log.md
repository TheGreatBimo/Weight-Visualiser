# Logs

Linear network's weight map looks as intended and resembles actual recognizable digits (to some extent).

Expectation on non-linear network's weight map:
Still recognizable features like edges and curves, mostly short due to nonlinear network having 100 hidden neurons.
I think some features may repeat, but the overall map should still be interpretable. I also expect some maps that are simply dot-like figures, which may be due to the network learning to recognize specific pixels rather than features.

Commentary on non-linear network's weight map:
Some of the weight maps show recognizable features like edges and curves, but many of them are abstract mess. Many of them don't give an impression of a clear feature. 
Suggestion: I should set the smallest weights just to black color to make the weights with more magnitude stand out more. This may help in interpreting the weight maps better.