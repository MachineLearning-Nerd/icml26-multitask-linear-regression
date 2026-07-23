# Method

The implementation exposes the exact objective and uses an ADMM group-shrinkage
step for the unsquared seminorm. We verify the prediction-space identity on
singular raw designs, positive homogeneity, agreement between ADMM and the exact
common-geometry Huber reduction, and an independent SciPy minimizer from three
starts. The historical squared-penalty estimator is retained only as a negative
control.
