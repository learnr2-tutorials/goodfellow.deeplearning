# Plan: goodfellow.deeplearning

One tutorial per chapter of *Deep Learning* (2016), in the book’s order,
20 in all. `ordering` is the chapter number. Read `PROJECT-GUIDE.md`
before writing any of them, and copy the reference tutorial,
`inst/tutorials/linear-algebra/`.

Status: **written** means the tutorial exists and passes the static
check; **planned** means only this row exists. All 20 are written. The
table records the plan; *Where the tutorials depart from the plan*,
below it, records what was written instead.

The book has no code and almost no data. Every topic below therefore
works either the chapter’s own example, regenerated with a seed given in
the prompt, or a small dataset that ships with **scikit-learn**
(`load_digits()`, `load_iris()`, `load_breast_cancer()`,
`load_diabetes()`), which needs no download. Where a topic needs a file,
the row says where it comes from; it ships once, in the `data/` of the
first tutorial that uses it. A topic must end on a finding not already
listed under *Discoveries already made* in `PROJECT-GUIDE.md`.

**PyTorch** (CPU) appears only where a trained network is the point:
Chapters 6, 7, 9, 10, 14, and 20. Everything else is **NumPy**,
**SciPy**, and **scikit-learn**. Every tutorial must run all its Python
in well under 15 seconds on a CI runner; `tools/run_chunks.py` reports
the total.

## Chapter 1

Chapter 1 does support a real tutorial, built on two examples the
chapter itself gives: the Cartesian-versus-polar representation of two
classes (its Figure 1.1, regenerated with our own numbers), and the
first-wave linear models (the perceptron and ADALINE, trained by
stochastic gradient descent) on Fisher’s iris data, which the chapter’s
history of dataset sizes names. It was not written first because the
reference tutorial must show the pattern of the mathematical chapters (2
to 5, 13 to 20) that most of the book follows; the first two tutorials
are Chapters 2 and 3.

## Tutorials

| ordering | slug | title | chapter | topic 1: data or worked example (source) | topic 2: data or worked example (source) | status |
|----|----|----|----|----|----|----|
| 1 | `introduction` | Introduction | [Chapter 1](https://www.deeplearningbook.org/contents/intro.html) | **Representations matter.** Two classes on concentric rings, simulated (seed 1) after the chapter’s Figure 1.1; a linear classifier (**scikit-learn** logistic regression) fails in Cartesian coordinates and succeeds in polar ones. Ends on accuracy or decision regions in both coordinate systems. | **The first wave of linear models.** Fisher’s iris (`load_iris()`, two species): a perceptron and an ADALINE trained by stochastic gradient descent, written in **NumPy**, then the XOR inputs that no linear model can separate. Ends on training error by epoch. Drops carry the chapter’s history (three waves, dataset and network growth, ImageNet top-5 error from 26.1% to 15.3% to 3.6%). | written |
| 2 | `linear-algebra` | Linear Algebra | [Chapter 2](https://www.deeplearningbook.org/contents/linear_algebra.html) | **Matrices, inverses and norms.** Small hand-made matrices; the chapter’s warning that an explicit inverse loses precision, tested on Hilbert matrices of size 2 to 12 (`scipy.linalg.hilbert()`). | **Decompositions and principal components.** Eigendecomposition, SVD, and pseudoinverse on small matrices; PCA derived from the eigenvectors of XᵀX on the **scikit-learn** digits (`load_digits()`, 1,797 images of 8 by 8 pixels). | written |
| 3 | `probability-information` | Probability and Information Theory | [Chapter 3](https://www.deeplearningbook.org/contents/prob.html) | **Distributions, dependence and mixtures.** Joint, marginal, and conditional distributions of the first die and the larger of two dice (exact, by counting); the chapter’s y = s x example of dependence with zero covariance (seed 1); a three-component Gaussian mixture with isotropic, diagonal, and full covariances (seed 1) and its posteriors by Bayes’ rule. | **Common functions and information theory.** Sigmoid and softplus identities; the chapter’s change-of-variables example y = x / 2; self-information, binary entropy, and discrete KL divergence; one Gaussian fitted to a two-peaked mixture by each direction of the KL divergence (the chapter’s Figure 3.6, our own numbers). | written |
| 4 | `numerical-computation` | Numerical Computation | [Chapter 4](https://www.deeplearningbook.org/contents/numerical.html) | **Overflow, underflow and conditioning.** The chapter’s softmax example: inputs of size 1,000 overflow, and subtracting the maximum fixes it; log-sum-exp; the condition number of small matrices, linked back to the Hilbert matrices of Chapter 2 (made-up and computed numbers). | **Gradient-based optimization.** The chapter’s Section 4.5 example, minimizing ½‖Ax − b‖² for a simulated A and b (seed 1): gradient descent at several step sizes, Newton’s method in one step, and the constrained version xᵀx ≤ 1 by the KKT conditions. Ends on loss by iteration for each step size, with the largest step diverging. | written |
| 5 | `machine-learning-basics` | Machine Learning Basics | [Chapter 5](https://www.deeplearningbook.org/contents/ml.html) | **Capacity, overfitting and regularization.** The chapter’s Figure 5.2 setup regenerated (seed 1): a quadratic truth, polynomial fits of increasing degree, training and test error against capacity, then weight decay (Figure 5.5) at several strengths, with a validation set to pick it. | **Estimators, bias and variance.** The chapter’s own estimators by simulation (seed 1): the Bernoulli mean, the Gaussian sample variance with divisor m versus m − 1, and maximum likelihood as minimizing cross-entropy; stochastic gradient descent for linear regression on `load_diabetes()`. Ends on bias and variance against sample size. | written |
| 6 | `feedforward-networks` | Deep Feedforward Networks | [Chapter 6](https://www.deeplearningbook.org/contents/mlp.html) | **Learning XOR.** The chapter’s exact XOR network (its W, c, w, and b) checked in **NumPy**, then a linear model that fails and a two-unit ReLU network trained with **PyTorch** (seed 1) that succeeds. | **Back-propagation and hidden units.** Gradients of a small network by hand-coded back-propagation versus **PyTorch** autograd versus finite differences; ReLU, logistic sigmoid, and tanh hidden units compared on `load_digits()`. Ends on validation accuracy by hidden-unit type or width. | written |
| 7 | `regularization` | Regularization for Deep Learning | [Chapter 7](https://www.deeplearningbook.org/contents/regularization.html) | **Parameter norm penalties.** L2 and L1 penalties on linear regression for `load_diabetes()` (**scikit-learn**): coefficient paths, and the L1 penalty setting weights exactly to zero. | **Early stopping, dropout and augmentation.** A small **PyTorch** MLP on `load_digits()` (seed 1): training versus validation loss by epoch, with and without dropout; one-pixel shifts as dataset augmentation. Ends on validation loss by epoch. | written |
| 8 | `optimization` | Optimization for Training Deep Models | [Chapter 8](https://www.deeplearningbook.org/contents/optimization.html) | **Batch, minibatch and stochastic gradients.** Logistic regression on `load_breast_cancer()` written in **NumPy**: the gradient estimate’s error against minibatch size, and loss by epoch for batch and stochastic gradient descent. | **Momentum and adaptive learning rates.** Gradient descent, momentum, Nesterov momentum, AdaGrad, RMSProp, and Adam on an ill-conditioned two-dimensional quadratic (made-up numbers, after the chapter’s Figure 8.5). Ends on the paths taken by each method. | written |
| 9 | `convolutional-networks` | Convolutional Networks | [Chapter 9](https://www.deeplearningbook.org/contents/convnets.html) | **Convolution and pooling.** Convolution and cross-correlation by hand in **NumPy** on `load_digits()` images; the chapter’s two-pixel edge detector (Figure 9.6) and its cost against a dense matrix; max pooling and invariance to one-pixel shifts. | **A small convolutional network.** A **PyTorch** convolutional network against an MLP with similar parameter counts on `load_digits()` (seed 1), tested on shifted images. Ends on test accuracy on shifted digits. | written |
| 10 | `recurrent-networks` | Sequence Modeling: Recurrent and Recursive Nets | [Chapter 10](https://www.deeplearningbook.org/contents/rnn.html) | **Unfolding and long-term dependencies.** Repeated multiplication by a recurrent weight matrix (Section 10.7) in **NumPy**: gradients that vanish or explode with the largest eigenvalue, then gradient clipping. | **Recurrent networks and the LSTM.** A vanilla RNN and an LSTM in **PyTorch** (seed 1) on a synthetic task that must remember a value across a growing lag. Keep sequences short and training to a few seconds. Ends on accuracy by lag for each model. | written |
| 11 | `practical-methodology` | Practical Methodology | [Chapter 11](https://www.deeplearningbook.org/contents/guidelines.html) | **Performance metrics.** Logistic regression on `load_breast_cancer()`: precision, recall, F-score, the precision-recall curve, and coverage when the model may decline to decide. | **Selecting hyperparameters.** Grid search versus random search (the chapter’s Figure 11.2) for a **scikit-learn** MLP or SVM on `load_digits()`, and a learning curve to judge whether more data would help. Ends on validation error by search budget. | written |
| 12 | `applications` | Applications | [Chapter 12](https://www.deeplearningbook.org/contents/applications.html) | **Preprocessing images.** Global contrast normalization and whitening of `load_digits()` images (Section 12.2.1). | **Language models.** Unigram, bigram, and trigram models with smoothing (Section 12.4.1) on a public-domain novel from Project Gutenberg, shipped in `data/` with its provenance; perplexity on held-out text. Ends on held-out perplexity by n. | written |
| 13 | `linear-factor-models` | Linear Factor Models | [Chapter 13](https://www.deeplearningbook.org/contents/linear_factors.html) | **Probabilistic PCA and factor analysis.** Simulated data (seed 1) with unequal noise per variable: **scikit-learn** PCA versus factor analysis, and the log-likelihood of each. | **Independent component analysis and sparse coding.** Two or three synthetic source signals mixed linearly (seed 1), unmixed by FastICA; sparse coding of `load_digits()` with a learned dictionary. Ends on recovered versus true sources. | written |
| 14 | `autoencoders` | Autoencoders | [Chapter 14](https://www.deeplearningbook.org/contents/autoencoders.html) | **Undercomplete autoencoders.** A linear autoencoder with a 10-unit code, trained with **PyTorch** on `load_digits()`, against the 10-component PCA of Chapter 2: the same reconstruction error and the same subspace. | **Denoising autoencoders.** A nonlinear denoising autoencoder on `load_digits()` with masking or Gaussian noise (seed 1). Ends on reconstruction error by noise level, or on noisy, clean, and denoised images. | written |
| 15 | `representation-learning` | Representation Learning | [Chapter 15](https://www.deeplearningbook.org/contents/representation.html) | **Learned features with few labels.** Semi-supervised learning on `load_digits()`: features from PCA or an autoencoder versus raw pixels, with 10 to 500 labeled images. | **Distributed representations and depth.** The chapter’s counting argument for distributed versus one-hot codes (Section 15.4), and the number of linear regions a random ReLU network cuts a line into, against depth at a fixed number of units (Section 15.5), in **NumPy**. Ends on regions by depth. | written |
| 16 | `structured-models` | Structured Probabilistic Models for Deep Learning | [Chapter 16](https://www.deeplearningbook.org/contents/graphical_models.html) | **Directed models.** The chapter’s relay-race example (Alice, Bob, Carol) with made-up times (seed 1): parameter counts for the full table versus the factorization, and ancestral sampling. | **Undirected models.** A small Ising-style model or RBM with an exact partition function found by enumeration, then Gibbs sampling checked against it. Ends on sampled versus exact probabilities. | written |
| 17 | `monte-carlo` | Monte Carlo Methods | [Chapter 17](https://www.deeplearningbook.org/contents/monte_carlo.html) | **Monte Carlo and importance sampling.** Estimates of an expectation with plain Monte Carlo and with importance sampling under several proposals (seed 1); the variance of each, and the optimal proposal. | **Markov chains and mixing.** Gibbs sampling for a correlated Gaussian and for a two-mode distribution (the chapter’s Figure 17.1), then tempering to mix between modes. Ends on chains that stay in one mode against chains that cross. | written |
| 18 | `partition-function` | Confronting the Partition Function | [Chapter 18](https://www.deeplearningbook.org/contents/partition.html) | **The log-likelihood gradient.** A tiny RBM on synthetic binary patterns (bars and stripes on a 3 by 3 grid) with an exact partition function: the positive and negative phases, and contrastive divergence against the exact gradient. | **Estimating the partition function.** Annealed importance sampling against the exact value for the same RBM, and noise-contrastive estimation of a one-dimensional density. Ends on the estimate’s error by number of intermediate distributions. | written |
| 19 | `approximate-inference` | Approximate Inference | [Chapter 19](https://www.deeplearningbook.org/contents/inference.html) | **Expectation maximization.** EM for a two-component Gaussian mixture (seed 1), with the evidence lower bound rising at every step to meet the log-likelihood (Section 19.2). | **Variational inference.** Mean-field variational inference for a correlated two-dimensional Gaussian (Section 19.4): the factorized q matches the means but underestimates the spread. Ends on the true density against the fitted q. | written |
| 20 | `deep-generative-models` | Deep Generative Models | [Chapter 20](https://www.deeplearningbook.org/contents/generative_models.html) | **Boltzmann machines.** An RBM on binarized `load_digits()` trained by contrastive divergence (**NumPy** or **scikit-learn**’s `BernoulliRBM`), with samples drawn by block Gibbs sampling. | **Back-propagation through random operations.** The reparameterization trick in one dimension (Section 20.9), then a small variational autoencoder on `load_digits()` in **PyTorch** (seed 1). Keep training to a few seconds. Ends on reconstructions or samples. | written |

## Where the tutorials depart from the plan

The rows above are the plan, kept as written. Each tutorial was written
to its row’s two topics, in that order, except as follows. A chapter not
listed here follows its row; the differences below are small and listed
for completeness.

- **Chapter 1.** As planned.
- **Chapter 4.** The constrained problem (xᵀx at most 1) is solved
  twice, by the KKT conditions and by stepping downhill and pulling the
  point back into the unit ball. Both give the same x and a loss of
  122.695.
- **Chapter 5.** The second topic closes on the squared bias, variance,
  and mean squared error of the two variance estimators (divisor m and
  m - 1) by sample size, as planned.
- **Chapter 6.** The seed-1 two-unit XOR network fails: only 3 of 20
  seeds solve it, and 19 of 20 do with 8 units. That failure became the
  lesson, so the topic ends on training loss for 20 seeds, not on one
  successful network. The second topic hand-codes back-propagation and
  checks it against autograd and finite differences, as planned.
- **Chapter 7.** Training is full-batch, not minibatch, and the later
  chunks reuse a `curves` data frame built once instead of retraining
  the networks. The three remedies (early stopping, dropout, shifted
  copies) share one plot of validation loss over 1,000 steps.
- **Chapter 8.** The canyon is a made-up quadratic with curvatures 1 and
  100, not a copy of the chapter’s figure, and six optimizers cross it
  (gradient descent, momentum, Nesterov momentum, AdaGrad, RMSProp,
  Adam). One optimizer function is written once and reused across
  chunks. The first topic is NumPy only and adds a run with a falling
  learning rate.
- **Chapter 9.** As planned. The convolutional network and the MLP are
  tested on digits shifted by 3 pixels either way.
- **Chapter 10.** As planned, with a tanh network added to the linear
  recurrences in the first plot, and gradient clipping shown on the
  spectral-radius-1.1 case.
- **Chapter 11.** The learning curve opens the second topic, before the
  grid-versus-random comparison, which tunes a support vector machine on
  `load_digits()`.
- **Chapter 12.** As planned. The first topic tests classifiers on
  digits faded toward gray, to show what contrast normalization buys.
  The Emma text ships in `inst/tutorials/applications/data/` with its
  README.
- **Chapter 13.** As planned. Probabilistic PCA and factor analysis are
  scored by cross-validated log-likelihood; the signals for FastICA are
  a sine, a square, and a sawtooth wave.
- **Chapter 14.** As planned. The undercomplete topic adds a nonlinear
  autoencoder to the linear one and compares the linear one’s subspace
  with PCA’s by principal angles. The denoising autoencoder is
  overcomplete and trained at noise 0.3.
- **Chapter 15.** The first topic uses Isomap and PCA codes against raw
  pixels, not an autoencoder. The second topic counts regions of a line
  cut by ReLU networks, both random ones and one whose folding weights
  are set by hand, as well as the one-hot against distributed counting
  argument; the hand-set folding network was not in the plan.
- **Chapter 16.** The undirected topic uses a small RBM (4 visible, 3
  hidden units), not an Ising grid, and also works the chapter’s
  housemates-and-colds example. The directed topic measures training
  data saved by the factorization, using 110,000 simulated relay races.
- **Chapter 17.** Gibbs sampling for the two-mode distribution draws
  from a 1,001-point grid, and tempering is parallel tempering (swaps
  with a flatter chain).
- **Chapter 18.** The order of the second topic is reversed:
  noise-contrastive estimation first, then annealed importance sampling,
  which ends on log Z error by number of annealing steps. The
  bars-and-stripes patterns number 14 on the 3 by 3 grid.
- **Chapter 19.** As planned.
- **Chapter 20.** The RBM is scikit-learn’s `BernoulliRBM`. The second
  topic compares the reparameterization trick with the REINFORCE (score
  function) estimator before training a variational autoencoder with a
  two-dimensional code and decoding a 10 by 10 grid of codes.

PyTorch (CPU) is used by Chapters 6, 7, 9, 10, 14, and 20, as planned.
Chapter 8 does not use it.

## Notes for authors

- **Slugs** are at most 30 characters; `structured-models` is shortened
  from the chapter title, which stays the tutorial’s title.
- **Before writing,** download the chapter’s page from the book’s site
  into your own folder under `sources/goodfellow.deeplearning/`, extract
  its text (see `PROJECT-GUIDE.md`, *The source*), and read it whole.
- **Topics follow the chapter’s order.** Merge its sections into two; a
  section that is not a topic becomes knowledge drops.
- **Compute.** The four rows that train networks over many steps
  (Chapters 7, 10, 14, 20) are the most likely to be slow. If a topic
  cannot finish in a few seconds on a CPU, shrink the model, not the
  data, and say so in a drop; raise it before saving a fitted model as a
  file (style rules §5).
