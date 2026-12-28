<!-- README.md is generated from README.Rmd. Edit ONLY this file if you need to make a change in README.md. But, after you edit it, you run `rmarkdown::render("README.Rmd")` in order to create the new README.md, which is the thing which is actually used. -->

# Deep Learning Tutorials

<!-- badges: start -->
[![R build status](https://github.com/learnr2-tutorials/goodfellow.deeplearning/workflows/R-CMD-check/badge.svg)](https://github.com/learnr2-tutorials/goodfellow.deeplearning/actions)
<!-- badges: end -->

Package website: <https://learnr2-tutorials.github.io/goodfellow.deeplearning/>

## About this package

**goodfellow.deeplearning** is a collection of tutorials, one per chapter, accompanying [*Deep Learning*](https://www.deeplearningbook.org) by Ian Goodfellow, Yoshua Bengio, and Aaron Courville. Students work through the linear algebra, probability, information theory, and numerical computation behind deep learning, then feedforward, convolutional, and recurrent networks, regularization, and optimization, in Python with **NumPy**, **pandas**, **Matplotlib**, **scikit-learn**, and **PyTorch**, using AI to build an analysis in their own `work.qmd` Quarto document and explaining their tables and graphics out loud. Built with **[learnr2](https://github.com/PPBDS/learnr2)**.

The book is free to read online but carries no open license, so the tutorials restate its ideas in their own words, with their own examples, code, and figures. Each tutorial links to its chapter.

## Installation

``` r
remotes::install_github("learnr2-tutorials/goodfellow.deeplearning", dependencies = TRUE)
```

The tutorials run Python through **reticulate**. They need Python 3.10 or later with numpy, pandas, matplotlib, scipy, scikit-learn, and jupyter. Tutorials 6, 7, 9, 10, 14, and 20, which train networks, also need the CPU build of torch.

## Suggested paths

- **Mathematical foundations:** Tutorials 1 through 5, the book's Part I, covering linear algebra, probability and information theory, numerical computation, and machine learning basics.
- **Modern practical networks:** Tutorials 2 through 5 for the foundations, then Tutorials 6 through 12, the book's Part II, on feedforward networks, regularization, optimization, convolutional and recurrent networks, practical methodology, and applications.
- **Research topics:** Tutorials 13 through 20, the book's Part III, after Part I. Tutorial 14 on autoencoders reuses the principal components analysis of handwritten digits from Tutorial 2.

## Tutorials

``` r
learnr2::run_tutorial(name = "linear-algebra",
                      package = "goodfellow.deeplearning")
```

### Part I: Applied Math and Machine Learning Basics

- *Introduction* ("introduction"). Chapter 1.
- *Linear Algebra* ("linear-algebra"). Chapter 2.
- *Probability and Information Theory* ("probability-information"). Chapter 3.
- *Numerical Computation* ("numerical-computation"). Chapter 4.
- *Machine Learning Basics* ("machine-learning-basics"). Chapter 5.

### Part II: Modern Practical Deep Networks

- *Deep Feedforward Networks* ("feedforward-networks"). Chapter 6.
- *Regularization for Deep Learning* ("regularization"). Chapter 7.
- *Optimization for Training Deep Models* ("optimization"). Chapter 8.
- *Convolutional Networks* ("convolutional-networks"). Chapter 9.
- *Sequence Modeling: Recurrent and Recursive Nets* ("recurrent-networks"). Chapter 10.
- *Practical Methodology* ("practical-methodology"). Chapter 11.
- *Applications* ("applications"). Chapter 12.

### Part III: Deep Learning Research

- *Linear Factor Models* ("linear-factor-models"). Chapter 13.
- *Autoencoders* ("autoencoders"). Chapter 14.
- *Representation Learning* ("representation-learning"). Chapter 15.
- *Structured Probabilistic Models for Deep Learning* ("structured-models"). Chapter 16.
- *Monte Carlo Methods* ("monte-carlo"). Chapter 17.
- *Confronting the Partition Function* ("partition-function"). Chapter 18.
- *Approximate Inference* ("approximate-inference"). Chapter 19.
- *Deep Generative Models* ("deep-generative-models"). Chapter 20.
