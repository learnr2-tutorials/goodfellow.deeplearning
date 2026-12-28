# Project guide: goodfellow.deeplearning

`goodfellow.deeplearning` is a learnr2 tutorial package with one
tutorial per chapter of *Deep Learning* (2016) by Ian Goodfellow, Yoshua
Bengio, and Aaron Courville: the linear algebra, probability,
information theory, numerical computation, and machine learning basics
of Part I; the feedforward, convolutional, and recurrent networks,
regularization, optimization, methodology, and applications of Part II;
and the linear factor models, autoencoders, representation learning,
structured probabilistic models, Monte Carlo methods, partition
functions, approximate inference, and deep generative models of Part
III. The tutorials teach in Python.

## Read first: making-tutorials

The rules for every tutorial live in
**[learnr2-tutorials/making-tutorials](https://github.com/learnr2-tutorials/making-tutorials)**
(locally:
[`../making-tutorials/`](https://learnr2-tutorials.github.io/making-tutorials/)):
its
[guide](https://github.com/learnr2-tutorials/making-tutorials/blob/main/guide.md),
[style
rules](https://github.com/learnr2-tutorials/making-tutorials/blob/main/style.md),
and
[philosophy](https://github.com/learnr2-tutorials/making-tutorials/blob/main/philosophy.md).
Read them first. They are the default contract and win wherever this
file is silent.

This file is the package’s `PROJECT-GUIDE.md`, which the guide requires
of every collection (§1, *The project guide*). It says only what is
specific to this package: its source, what the guide leaves to the
project, and the departures. `CLAUDE.md` only imports it. Both are
build-ignored, and so is `PLAN.md`, the chapter-by-chapter plan of
topics and data. When a lesson learned here applies to every collection,
fix it in making-tutorials, not here.

## The source

**[*Deep Learning*](https://www.deeplearningbook.org)** (1st edition,
MIT Press, 2016) by Ian Goodfellow, Yoshua Bengio, and Aaron Courville.
The book is free to read online, one HTML page per chapter at
`https://www.deeplearningbook.org/contents/<page>.html` (the pages are
listed below). There is no PDF, no source repository, no code, and no
data. The authors’ FAQ says their contract with MIT Press forbids a PDF,
and that the HTML format is “a sort of weak DRM” meant “to discourage
unauthorized copying/editing of the book.”

**Working from the HTML.** Each chapter page is a `pdf2htmlEX` rendering
of the printed page, with the text in positioned `div` elements.
Download the page into your own folder,
`sources/goodfellow.deeplearning/html/`, never into the package, and
extract its text with
`python3 -I tools/extract_chapter.py <page.html> <chapter.txt>`, which
joins the text of each printed line and turns only the wider spacers
into spaces. The result reads cleanly, but equations come out as
scattered symbols, so read every equation and figure in a browser on the
book’s page.

| \# | Page | Chapter |
|----|----|----|
| 1 | [`intro`](https://www.deeplearningbook.org/contents/intro.html) | Introduction |
| 2 | [`linear_algebra`](https://www.deeplearningbook.org/contents/linear_algebra.html) | Linear Algebra |
| 3 | [`prob`](https://www.deeplearningbook.org/contents/prob.html) | Probability and Information Theory |
| 4 | [`numerical`](https://www.deeplearningbook.org/contents/numerical.html) | Numerical Computation |
| 5 | [`ml`](https://www.deeplearningbook.org/contents/ml.html) | Machine Learning Basics |
| 6 | [`mlp`](https://www.deeplearningbook.org/contents/mlp.html) | Deep Feedforward Networks |
| 7 | [`regularization`](https://www.deeplearningbook.org/contents/regularization.html) | Regularization for Deep Learning |
| 8 | [`optimization`](https://www.deeplearningbook.org/contents/optimization.html) | Optimization for Training Deep Models |
| 9 | [`convnets`](https://www.deeplearningbook.org/contents/convnets.html) | Convolutional Networks |
| 10 | [`rnn`](https://www.deeplearningbook.org/contents/rnn.html) | Sequence Modeling: Recurrent and Recursive Nets |
| 11 | [`guidelines`](https://www.deeplearningbook.org/contents/guidelines.html) | Practical Methodology |
| 12 | [`applications`](https://www.deeplearningbook.org/contents/applications.html) | Applications |
| 13 | [`linear_factors`](https://www.deeplearningbook.org/contents/linear_factors.html) | Linear Factor Models |
| 14 | [`autoencoders`](https://www.deeplearningbook.org/contents/autoencoders.html) | Autoencoders |
| 15 | [`representation`](https://www.deeplearningbook.org/contents/representation.html) | Representation Learning |
| 16 | [`graphical_models`](https://www.deeplearningbook.org/contents/graphical_models.html) | Structured Probabilistic Models for Deep Learning |
| 17 | [`monte_carlo`](https://www.deeplearningbook.org/contents/monte_carlo.html) | Monte Carlo Methods |
| 18 | [`partition`](https://www.deeplearningbook.org/contents/partition.html) | Confronting the Partition Function |
| 19 | [`inference`](https://www.deeplearningbook.org/contents/inference.html) | Approximate Inference |
| 20 | [`generative_models`](https://www.deeplearningbook.org/contents/generative_models.html) | Deep Generative Models |

`PLAN.md` gives each tutorial’s slug, title, topics, and data.

## License: none stated, so we restate

**License: none stated.** Neither the book’s site nor its front matter
(`https://www.deeplearningbook.org/front_matter.pdf`) states a license;
the book is free to read online, and the FAQ discourages copying
(above). Checked on 2026-12-27.

**The guide’s *restate* rules apply** (§7, *The source’s license*):

- Restate each chapter’s points in our own words. Copy no sentences, no
  code, and no figures. A short quotation, in quotation marks and
  attributed, is fine where the exact wording matters, but use it
  rarely.
- **No book figures.** Every plot is our own, drawn from our own code,
  so every plot is one the student can make. Where a chapter’s figure
  illustrates an idea (the KL divergence’s asymmetry, a Gaussian
  mixture), the tutorial may build its own version with its own numbers.
  No file named `fig-*` ships, and a test checks that.
- **No acknowledgment paragraph.** The Introduction’s first sentence
  links the chapter’s page and the book, and the Summary repeats it in
  the past tense. The tests check both links, and that no tutorial
  carries the “Many sentences in this tutorial come from”
  acknowledgment.
- **Check every tutorial** with
  `python3 tools/overlap.py <tutorial.qmd> <chapter.txt>`, where
  `<chapter.txt>` is the chapter’s extracted text. It must report
  `0 copied run(s) of 8+ words`. Also run it with `6` as a third
  argument and rewrite any whole clause it finds; short technical
  phrases (“the dot product of two vectors”) may stay.
- **Terms.** Italicize a term where a drop defines it, as the book bolds
  its terms. That is formatting, not copying.

## What this package sets

- **Package name.** `goodfellow.deeplearning` takes the lead author’s
  surname and the book’s title as one word. Not yet checked against CRAN
  with
  [`available.packages()`](https://rdrr.io/r/utils/available.packages.html),
  which needs a network.
- **Language: Python.** Answer chunks are `{python}` chunks run through
  **reticulate**; the student’s file is `work.qmd`, run by Quarto’s
  Jupyter engine (both are departures, below). Python 3.12, with
  **NumPy**, **pandas**, **Matplotlib**, **SciPy**, and
  **scikit-learn**. The first two tutorials were run locally with numpy
  2.5.5, pandas 3.1.2, matplotlib 3.11.2, scipy 1.18.1, and scikit-learn
  1.10.0. **PyTorch** (CPU build) is used only where a trained network
  is the point (Chapters 6, 7, 9, 10, 14, and 20; see `PLAN.md`). The
  Python packages are listed in DESCRIPTION’s `SystemRequirements` and
  installed by the R-CMD-check workflow, PyTorch from its CPU wheel
  index.
- **Reference tutorial:** `inst/tutorials/linear-algebra/`. Copy its
  patterns, listed below.
- **Students arrive** comfortable with Python, **NumPy**, **pandas**,
  and **Matplotlib**, at the level of the Part II to IV tutorials of
  [**vanderplas.handbook**](https://github.com/learnr2-tutorials/vanderplas.handbook),
  and with calculus. The book assumes no more mathematics than that; its
  Chapters 2 to 4 supply the rest.
- **Data.** The book has none. Each topic works the chapter’s own
  example with made-up or simulated numbers (guide §7, *Its kind of
  exercise*), or uses a dataset that ships inside **scikit-learn** and
  needs no download (`load_digits()`, `load_iris()`,
  `load_breast_cancer()`, `load_diabetes()`). A tutorial that needs a
  file ships it once, in the `data/` of the first tutorial that uses it,
  with `data/README.txt`, and later tutorials copy it in at render
  (guide §6, *Data handling*). No tutorial touches the network when it
  renders, so never use a **scikit-learn** `fetch_*()` function or a
  **torchvision** download. Only `applications` ships a data file,
  `data/emma.txt.gz`.
- **Random numbers.** Every answer chunk that draws random numbers makes
  its own generator, `np.random.default_rng(<seed>)`, and the prompt
  gives the seed, 1 unless the chapter suggests another. **PyTorch**
  chunks call `torch.manual_seed(<seed>)` in the chunk itself.
- **Compute.** All of a tutorial’s Python must run in a few seconds; the
  first two take under 1 second. Keep networks small, train on the full
  (small) dataset, and use full-batch or few-epoch training. Never
  cache.
- **Mathematics.** Students need not derive anything. A prompt asks for
  code that computes something; a drop states the result and what it
  means. Write prompts in words and plain symbols with no LaTeX, since
  `tools/fill_questions.py` copies the prompt as typed into the
  `question()` text: “the transpose of `T`”, “Tᵀ T”, “1 - sigmoid(z) =
  sigmoid(-z)”. Drops follow the same habit.
- **Voice questions:** exactly three per tutorial
  (`allow_audio = TRUE, allow_text = FALSE, max_seconds = 45`), each its
  own exercise: “Describe what this graphic shows.” after each topic’s
  finished plot, and one “In your own words, what is …?” that restates a
  recent drop. Never ask why. The Introduction says “Open this tutorial
  in Chrome or Edge, so that its voice questions work.” A test counts
  the three.
- **Further reading** in each Summary: a source the chapter itself
  recommends, when it has a stable free page (Chapter 3 links MacKay’s
  *Information Theory, Inference, and Learning Algorithms*), or the
  documentation of the package that does the work.

## Plot finishing

Matplotlib, with the four slots of the style rules (§6):

- `fig.suptitle()` for the Title-Case title
  (`fontsize=13, fontweight="bold", y=0.98`), `ax.set_title()` for the
  subtitle that states the takeaway
  (`fontsize=10, color="#444444", pad=10`), human-readable axis labels,
  and `fig.text(0.01, 0.01, "Source: ...")` for the caption. A simulated
  or computed plot’s caption says so and gives the seed (“Source:
  simulated mixture, 1,500 points, seed 1”).
- `ax.spines[["top", "right"]].set_visible(False)`,
  `ax.grid(True, alpha=0.3)`, `figsize=(7.2, 4.5)`, and
  `fig.tight_layout(rect=[0, 0.04, 1, 0.93])`, all in the visible code.
  No `#| fig-width:` or `#| fig-height:` options (a test checks).
- Percentages through `matplotlib.ticker.PercentFormatter`. A finished
  density plot drops its vertical axis (`ax.set_yticks([])` and the left
  spine). A legend that would cover points goes outside the axes.
- The rough plot is the library’s defaults with only what the prompt
  asked for.

## Patterns from the reference tutorial

- **Each answer chunk is the whole working chunk**, rebuilding every
  object it uses, because `show_file("work.qmd")` shows only the last
  chunk and each answer must match it. The `setup-py` chunk holds only
  the imports.
- **Tables** are small `pandas` objects built in one expression, rounded
  in the code to the digits the drop cites. Add `+ 0.0` to a rounded
  result that could print `-0.0`.
- **Floating-point noise.** Numbers near machine precision differ
  between macOS and the Linux CI runner. Never cite such a number’s
  digits in a drop or alt text; state its order of magnitude (“around
  10^-15”) or a comparison that holds on any machine. Find ties with
  `np.isclose()`, not by position.
- **Prompts** state the goal in about 40 words or fewer, name objects
  the student must reuse (`A`, `joint`, `mix`), and give every seed,
  size, and value needed to match our numbers. Long parameter lists go
  in a ```` ```default ```` block under the prompt, as in Chapter 3’s
  mixture.
- **Topic openings** are two sentences: what the topic’s idea is, then
  what the section does.
- **Drops** teach the chapter’s point in our words, tied to a number
  from the output just shown. The chapter’s other examples and sections
  become drops.
- **The Introduction** has two exercises when the tutorial ships no
  data, and the standard third (create `data/`) when it does.

## Tools

All build-ignored, in `tools/`. Run them with any Python that has the
packages above.

- `run_chunks.py <qmd> [outdir]` runs every `{python}` chunk in order,
  as the render does, prints each chunk’s output under its label, saves
  each figure as a PNG, and reports the total time. **Every number in a
  drop, a model answer, or alt text must come from this output.** Look
  at every saved figure before writing its alt text.
- `fill_questions.py <qmd>` replaces every `question("AUTO", ...)` with
  a plain-text copy of the prompt above it. Write `"AUTO"` while
  drafting and run this after every prompt edit; the tests fail if any
  `"AUTO"` is left.
- `lint_prose.py <qmd>` flags long prompts, drops over two sentences,
  semicolons, exclamation and question marks, numbers in backticks, and
  a voice count other than three.
- `overlap.py <qmd> <chapter.txt> [n]` lists runs of `n` (default 8) or
  more words shared with the chapter.
- `extract_chapter.py <page.html> <chapter.txt>` turns a downloaded
  chapter page into text for reading and for `overlap.py`.

Then run `learnr2::check_tutorial("inst/tutorials/<slug>")` and leave it
at zero findings. Do not render; CI renders.

## Discoveries already made

A later tutorial must end its topics on findings not listed here. Add
each tutorial’s findings when it is written.

- **Chapter 2.** Recovering x = (1, …, 1) from Hilbert systems of size 2
  to 12, multiplying by the inverse gives a larger error than a linear
  solver, and both errors grow from around 10^-15 to more than 0.1. In
  the **scikit-learn** digits, pixels 0, 32, and 39 are blank in every
  image, so XᵀX has three zero eigenvalues; the first principal
  component carries 14.89% of the variation, 10 components keep 73.82%,
  and the reconstruction error equals the sum of the dropped
  eigenvalues.

- **Chapter 3.** The larger of two dice: P(6) = 11/36, and knowing it is
  6 raises the chance that the first die is 6 from 0.167 to 0.545. The y
  = s x example has covariance near 0 but correlation 1 between \|x\|
  and \|y\|. A three-component mixture (weights 0.5, 0.3, 0.2) gives the
  point (-2, 2), equally far from two means, to component 1 with
  probability 0.977. Fitting one Gaussian to a two-peaked mixture:
  minimizing KL(p \|\| q) matches p’s mean and standard deviation (0 and
  2.6249) and spans both peaks, while minimizing KL(q \|\| p) sits on
  one peak (sd 0.8126), and each fit scores badly on the other direction
  (8.7441 against 1.0010).

- **Chapter 1.** On 600 points on two rings, one logistic regression
  gets 53.5% right in Cartesian coordinates and 99.2% in distance and
  angle. On two iris species the perceptron’s training error jumps
  between about 5% and 13% while the ADALINE’s settles near 5%; on XOR
  neither ever gets all four inputs right.

- **Chapter 4.** The relative error of Hilbert systems of size 2 to 12
  stays below the condition number times machine epsilon at every size.
  For minimizing half of the squared length of Ax - b, the fastest
  learning rate that converges, 0.003, sits just under the divergence
  edge at 0.00319, and the rate 0.0035 overshoots until its excess loss
  passes 10^17. With xᵀx at most 1 the constraint is active: the
  unconstrained answer has length 2.400, and the constrained one has
  length 1 and a loss of 122.695.

- **Chapter 5.** Weight decay on a degree-9 polynomial: training error
  rises with the strength while validation and test error fall and then
  rise, and the strength chosen on validation lands near the lowest test
  error. Of two estimators of a normal variance, the one that divides by
  m has a lower mean squared error than the unbiased one (m - 1) at
  every sample size from 2 to

  50. 

- **Chapter 6.** A two-unit ReLU network for XOR started from seed 1
  does not solve it. Over 20 seeds only 3 reach a loss of 0 (the others
  stall at 1/4, 1/6, or 1/8), and 19 of 20 succeed with 8 units. On 500
  digits, ReLU and tanh units reach about 97% validation accuracy by 16
  hidden units while sigmoid units stall near 90%.

- **Chapter 7.** An L1 penalty drives the ten diabetes weights to
  exactly zero one after another; body mass index and `s5` are the last
  two left, and all are zero near a strength of 2. On digits over 1,000
  full-batch steps, the plain network’s validation loss bottoms out near
  step 400 and then rises; training on shifted copies reaches the lowest
  loss, almost half the plain network’s, and dropout comes second.

- **Chapter 8.** On 569 breast tumors, stepping after every tumor drops
  the loss furthest in the first epoch, the batch run trails throughout,
  and a falling learning rate ends lowest. In a quadratic canyon with
  curvatures 1 and 100, momentum, Nesterov momentum, and Adam reach the
  minimum in 100 steps while gradient descent, AdaGrad, and RMSProp
  creep along the floor and stop short.

- **Chapter 9.** Moving a digit one pixel right changes nearly all
  active edge-detector outputs with no pooling and fewer than one in
  five with a max pool of width 5. A convolutional network and a
  feedforward network of similar size are both about 97% accurate
  unshifted, but on digits shifted by up to 3 pixels the feedforward
  network nears guessing and the convolutional network keeps much more
  accuracy.

- **Chapter 10.** Sent back 50 steps through a linear recurrence, the
  gradient shrinks at spectral radius 0.9, stays level at 1.0, and grows
  at 1.1, and a tanh network’s gradient shrinks fastest. On a
  remembered-number task, an LSTM recalls nearly all numbers to within
  0.1 at every lag from 1 to 24, while the plain recurrent network
  recalls about a third.

- **Chapter 11.** On the breast cancer data, a classifier that may
  decline to decide is perfect up to about 89% coverage, above the 98%
  target at 95% coverage, and 96.5% accurate when it decides every
  tumor. Tuning a support vector machine on digits, random search beats
  grid search at every budget of 4, 9, 16, and 25 trials, reaching 1.2%
  error after 4 while grid search gets no better than 1.4%.

- **Chapter 12.** Digits faded toward gray: a classifier on raw pixels
  falls to about 21% accuracy, while one on globally contrast-normalized
  pixels stays near 98%. In *Emma*, the interpolated n-gram models
  predict held-out text best at n = 2 (perplexity about 181), their
  training perplexity falls toward 1 as n grows, and add-one smoothing
  gets steadily worse.

- **Chapter 13.** On data simulated from two factors with unequal noise,
  cross-validated log-likelihood picks 2 components for factor analysis
  while probabilistic PCA keeps improving until 5. FastICA recovers a
  sine, a square, and a sawtooth wave from three mixtures almost
  exactly, up to sign and scale.

- **Chapter 14.** A linear autoencoder with a 10-number code levels off
  at the error of 10-component PCA, while a nonlinear one goes well
  below it. An overcomplete autoencoder trained on clean digits has an
  error that climbs almost as fast as the noise, while one trained at
  noise 0.3 keeps it low.

- **Chapter 15.** With 10 to 500 labeled digits, a 10-dimensional Isomap
  embedding beats 10 principal component codes and raw pixels
  throughout, with its biggest lead at 10 labels (81.2% against 65.0%).
  A 24-unit ReLU network with hand-set folding weights cuts a line into
  6,561 pieces with eight layers of 3, far above the one-layer limit of
  25, while random networks make fewer pieces as they deepen (about 7
  with twelve layers).

- **Chapter 16.** With 100 training relay races, the chain with lap
  tables can give 88% of new races a probability above zero, the chain
  of tables 36%, and the full table 15%; the full table needs about
  10,000 races to pass 90%. In a small RBM (4 visible, 3 hidden units),
  the share of 10,000 block Gibbs chains ending in each of the 16
  visible states matches the exact probability, from under 1% for 0000
  to about 41% for 1111.

- **Chapter 17.** Estimating P(x \> 3) for a standard normal from 1,000
  draws, importance sampling with a normal proposal of mean m has a
  relative error of about 82% at m = 0 (plain Monte Carlo), about 6%
  near m = 3, and about 48% at m = 6. For a two-mode distribution, a
  plain Gibbs chain stays near -2 for 2,000 sweeps, while a chain that
  swaps with a flatter chain jumps between modes hundreds of times.

- **Chapter 18.** On the 14 bars-and-stripes patterns, a small RBM
  trained with the exact gradient climbs close to the best possible
  log-likelihood, while one-step contrastive divergence levels off lower
  and wobbles. The error of annealed importance sampling for log Z falls
  from about 1 at one step to about 0.02 at 1,000 steps.

- **Chapter 19.** In expectation maximization for a two-component
  mixture, the evidence lower bound and the log-likelihood both level
  off near -971, and the bound touches the log-likelihood after every
  E-step and falls a little below it after every M-step. Mean-field
  variational inference for a negatively correlated Gaussian gets the
  means right but gives nearly round, axis-aligned, smaller ellipses.

- **Chapter 20.** Block Gibbs chains from an RBM trained on
  black-and-white digits start as noise and later show blocky strokes
  that look like digits. A variational autoencoder with a
  two-dimensional code decodes a grid of codes into soft, blurry digits
  that change gradually, with 0s at the bottom left, 9s and 7s at the
  top, and 1s, 2s, and 3s on the right.

## Which tutorials use what

All 20 tutorials exist, one per chapter, in the order of the table
above.

- **PyTorch (CPU)**: `feedforward-networks` (6), `regularization` (7),
  `convolutional-networks` (9), `recurrent-networks` (10),
  `autoencoders` (14), and `deep-generative-models` (20). The other 14
  use only **NumPy**, **SciPy**, **pandas**, **Matplotlib**, and
  **scikit-learn** (`optimization`, Chapter 8, is NumPy only).
- **scikit-learn datasets** (loaded at run time, no download):
  `load_digits()` in `linear-algebra`, `feedforward-networks`,
  `regularization`, `convolutional-networks`, `practical-methodology`,
  `applications`, `linear-factor-models`, `autoencoders`,
  `representation-learning`, and `deep-generative-models`; `load_iris()`
  in `introduction`; `load_diabetes()` in `machine-learning-basics` and
  `regularization`; `load_breast_cancer()` in `optimization` and
  `practical-methodology`.
- **Simulated or made-up numbers only**: `probability-information`,
  `numerical-computation`, `recurrent-networks`, `structured-models`,
  `monte-carlo`, `partition-function`, and `approximate-inference`.
- **Shipped data**: `applications` ships `data/emma.txt.gz`, the
  public-domain text of Jane Austen’s *Emma* from Project Gutenberg,
  with `data/README.txt` giving its source. It is the only data folder.
  No other tutorial uses it.

## Departures from the guide

- **Python instead of R** (guide §1–§6; style rules §4, §6). The source
  has no code, so the language is our choice, and deep learning is done
  in Python. Answer chunks are `{python}`, run through **reticulate**;
  widget chunks stay `{r}`; students still run `show_file()` in the R
  Terminal. The Python plot finish is above. Using the guide’s Python
  counterparts is not itself a departure; this entry records the choice
  of language.
- **`work.qmd` instead of `analysis.qmd`** (guide §2, §4, §5). Matching
  `vanderplas.handbook` and `PPBDS/techne.tutorials`, the student’s file
  is `work.qmd` (`work.html`, `work_files` in `.gitignore`, `work.qmd`
  on GitHub, and `quarto publish gh-pages work.qmd`). A test checks that
  no tutorial mentions `analysis.qmd`.
- **Made-up numbers and scikit-learn datasets in place of the chapter’s
  data** (guide §7, *Its data*). The book has no data of its own. Its
  examples are either abstract or use datasets (MNIST, ImageNet) far too
  large to ship or to train on in seconds. Topics therefore use the
  chapter’s worked examples with our own numbers, and **scikit-learn**’s
  bundled datasets, chiefly the 8 by 8 digits as a small stand-in for
  MNIST. Each tutorial says so in a drop the first time it uses one.
- **Not yet done.** The package has not been rendered or run through
  `R CMD check`; CI will do both. `man/` is written by hand to match
  `R/goodfellow.deeplearning-package.R`; regenerate it with
  `devtools::document()` when roxygen2 is available.
