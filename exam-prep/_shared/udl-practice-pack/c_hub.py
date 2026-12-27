TITLE = "UDL &mdash; past papers, split by chapter"
NAV = [('h','Start here'),
       ('a','What this is','what',''),
       ('a','The chapters','chaps',''),
       ('h','Reference'),
       ('a','One-page formula sheet','sheet',''),
       ('a','The 14 traps','traps',''),
       ('a','What was in the folder','sources','')]

BODY = r'''
<h1>UDL past papers, split by chapter</h1>
<p class="lede">Four past papers taken apart and sorted into your eight chapters,
so you can study a chapter and then immediately do its numericals. Every answer is
worked step by step with the arithmetic shown, and every number on these pages was
computed and checked in Python before it was written down.</p>

<h2 id="what">What this is</h2>
<div class="box refresh"><span class="tag">How each chapter page is built</span>
<p>Refresher &rarr; question &rarr; <b>hidden</b> walkthrough &rarr; pitfalls.
The answers sit behind a click so you can attempt each numerical on paper first;
&ldquo;Expand all&rdquo; and &ldquo;Print&rdquo; sit at the bottom right of every
page, and printing opens every answer so the page doubles as a plain answer key.</p>
</div>
<div class="box key"><span class="tag">One note before you start</span>
<p><b>The flows gap is now closed.</b> Q3B on the current midsem is a RealNVP
normalizing-flow question, and for a while no companion covered it. <b>Unit&nbsp;8,
Normalizing Flows</b>, was written from the Session&nbsp;7 lecture and now carries
that material, with <a href="U8-normalizing-flows/practice.html" style="color:#38f0d8">its
own practice page</a> like every other chapter.</p>
<p>Two smaller findings, both flagged in place: the SET 2 PCA matrix has
<b>irrational eigenvalues</b> and cannot be decomposed by hand, and the official
sparse-autoencoder solution contains an <b>arithmetic slip</b> that propagates
through its remaining steps.</p></div>

<h2 id="chaps">The chapters</h2>
<table>
<tr><th>Chapter</th><th>What you will drill</th><th>Marks</th></tr>
<tr><td class="u"><a href="U1-map-of-unsupervised-deep-learning/practice.html" style="color:#38f0d8"><b>U1</b> The map</a></td>
 <td>The shape of the paper, where every question lives, a route through the week</td><td>&mdash;</td></tr>
<tr><td class="u"><a href="U2-principal-component-analysis/practice.html" style="color:#38f0d8"><b>U2</b> PCA</a></td>
 <td>Eigen-decomposition by hand, variance retained, PCA scores, incremental PCA</td><td>~12</td></tr>
<tr><td class="u"><a href="U3-kernel-pca-ica-and-cca/practice.html" style="color:#38f0d8"><b>U3</b> Kernel PCA, ICA, CCA</a></td>
 <td>Complexity of the three PCAs, ICA applications</td><td>~7</td></tr>
<tr><td class="u"><a href="U4-autoencoders/practice.html" style="color:#38f0d8"><b>U4</b> Autoencoders</a></td>
 <td>Linear AE = PCA, forward and backward by hand, L2, transposed convolution</td><td>~20</td></tr>
<tr><td class="u"><a href="U5-sparse-autoencoders/practice.html" style="color:#38f0d8"><b>U5</b> Sparse autoencoders</a></td>
 <td>The KL penalty, and one complete update with it</td><td>~8</td></tr>
<tr><td class="u"><a href="U6-likelihood-and-autoregressive/practice.html" style="color:#38f0d8"><b>U6</b> Likelihood</a></td>
 <td>Laplace MLE four ways, density against probability</td><td>~18</td></tr>
<tr><td class="u"><a href="U7-masking-autoregressive/practice.html" style="color:#38f0d8"><b>U7</b> Masking autoregressive</a></td>
 <td>WaveNet arithmetic, MADE sampling, PixelCNN family, Parallel WaveNet</td><td>~14</td></tr>
<tr class="hi"><td class="u"><a href="U8-normalizing-flows/practice.html" style="color:#38f0d8"><b>U8</b> Normalizing flows</a></td>
 <td>Coupling layers, log-determinants, invertibility, dequantisation</td><td>~22</td></tr>
</table>

<h2 id="sheet">One-page formula sheet</h2>
<table>
<tr><th>Topic</th><th>Formula</th><th>Watch for</th></tr>
<tr><td><b>PCA</b></td><td>\(\Sigma v=\lambda v\); PC1 = largest \(\lambda\)</td>
 <td><b>Normalise</b> \(v\). \(\sum\lambda=\operatorname{tr}\Sigma\).</td></tr>
<tr><td><b>Variance kept</b></td><td>\(\frac{\lambda_1+\cdots+\lambda_k}{\operatorname{tr}\Sigma}\)</td>
 <td>Denominator is the trace, readable instantly.</td></tr>
<tr><td><b>PCA score</b></td><td>\(x^\top v\)</td><td>Plain dot product; no scaling.</td></tr>
<tr><td><b>2&times;2 shortcut</b></td><td>\(\begin{bmatrix}a&b\\b&a\end{bmatrix}\): \(\lambda=a\pm b\), \(v=[1,\pm1]\)</td>
 <td>Covers the linear-AE question outright.</td></tr>
<tr><td><b>PCA complexity</b></td><td>std \(O(Nd^2{+}d^3)\); rand \(O(Ndk)\); kernel \(O(N^2d{+}N^3)\)</td>
 <td>Kernel PCA is cubic in \(N\), not \(d\).</td></tr>
<tr><td><b>Linear AE, tied</b></td><td>\(W^\star=\) top unit eigenvector of \(\Sigma\)</td>
 <td>The learning rate is a distractor.</td></tr>
<tr><td><b>Output layer</b></td><td>binary &rarr; sigmoid + BCE; real &rarr; linear + MSE</td>
 <td>Decide from the data, not habit.</td></tr>
<tr><td><b>Output delta</b></td><td>\(\delta_{\text{out}}=o-y\)</td>
 <td>Do <b>not</b> re-apply \(\sigma'\). \(y=x\) in an AE.</td></tr>
<tr><td><b>Hidden delta</b></td><td>\(\delta_h=(W^{(2)\top}\delta_{\text{out}})\odot\sigma'(z_h)\)</td>
 <td>\(\sigma'(z)=\sigma(1-\sigma)\), max 0.25.</td></tr>
<tr><td><b>Sparsity KL</b></td><td>\(\rho\ln\frac{\rho}{\hat\rho}+(1-\rho)\ln\frac{1-\rho}{1-\hat\rho}\)</td>
 <td>Derivative \(-\frac{\rho}{\hat\rho}+\frac{1-\rho}{1-\hat\rho}\).</td></tr>
<tr><td><b>Sparse delta</b></td><td>\(\delta_h=(W^{(2)\top}\delta^{(2)}+\beta\,\mathrm{KL}')\odot\sigma'\)</td>
 <td>Sum <b>then</b> multiply by \(\sigma'\). Declare \(\beta\).</td></tr>
<tr><td><b>Transposed conv</b></td><td>\(H_{\text{out}}=(H_{\text{in}}-1)s+k\)</td>
 <td>Each input pixel <i>stamps</i> a scaled kernel.</td></tr>
<tr><td><b>Laplace MLE</b></td><td>\(\hat\mu=\) median, \(\hat b=\frac1n\sum|x_i-\hat\mu|\)</td>
 <td>Sort first. \(\hat\sigma=\sqrt2\,\hat b\) in the other form.</td></tr>
<tr><td><b>Laplace density</b></td><td>\(\frac{1}{2b}e^{-|x-\mu|/b}\); peak \(=\frac{1}{2b}\)</td>
 <td>Density, not probability. Peak bounds your answer.</td></tr>
<tr><td><b>Uniform\((a,b)\)</b></td><td>\(E[X^2]=\frac{(b-a)^2}{12}+\left(\frac{a+b}{2}\right)^2\)</td>
 <td>\(E[X^2]\ne(E[X])^2\).</td></tr>
<tr><td><b>WaveNet</b></td><td>\(y(t)=w_0x(t)+w_1x(t-d)\)</td>
 <td>Second tap at \(t-d\); index \(\le0\) is zero.</td></tr>
<tr><td><b>Receptive field</b></td><td>\((k-1)(2^L-1)+1\)</td><td>\(k\) = taps, \(d\) = gap.</td></tr>
<tr><td><b>Change of variables</b></td><td>\(p_X(x)=p_Z(z)\,\big|\det\frac{\partial z}{\partial x}\big|\)</td>
 <td>State <i>which</i> Jacobian. Multiply or divide follows.</td></tr>
<tr><td><b>Affine coupling</b></td><td>\(z_1=x_1,\; z_2=x_2e^{s(x_1)}+t(x_1)\)</td>
 <td>\(\log|\det J|=s(x_1)\). Off-diagonal never needed.</td></tr>
<tr><td><b>Std bivariate normal</b></td><td>\(p_Z(z)=\frac{1}{2\pi}e^{-(z_1^2+z_2^2)/2}\)</td>
 <td>\(\frac{1}{2\pi}=0.15915\).</td></tr>
<tr><td><b>Triangular matrix</b></td><td>\(\det=\prod\) diagonal</td>
 <td>The reason flows are built this way.</td></tr>
<tr><td><b>Invertibility</b></td><td>strictly monotonic \(\Leftrightarrow\) invertible</td>
 <td>Disprove with two inputs, one output.</td></tr>
</table>

<h2 id="traps">The 14 traps</h2>
<div class="box trap"><span class="tag">Each of these has cost marks in these papers</span>
<ol>
<li><b>Eigenvectors not normalised.</b> \([1,1,0]\) is not a principal component.</li>
<li><b>Components not sorted</b> by \(\lambda\) descending.</li>
<li><b>Variance retained divided by the wrong thing</b> &mdash; it is over the trace.</li>
<li><b>Re-applying \(\sigma'\) at the output.</b> With BCE+sigmoid or MSE+linear,
 \(\delta=o-y\) already.</li>
<li><b>Forgetting \(y=x\)</b> in an autoencoder.</li>
<li><b>Using the momentum constant</b> when the question says ordinary gradient
 descent.</li>
<li><b>Dropping the sparsity term</b>, or applying \(\sigma'\) to only one of the
 two contributions to \(\delta_h\).</li>
<li><b>\(\beta\) undeclared</b> in the sparse update.</li>
<li><b>Mean instead of median</b> for the Laplace location.</li>
<li><b>Wrong Laplace parameterisation</b> &mdash; \(b\) and \(\sigma\) differ by
 \(\sqrt2\).</li>
<li><b>Saying &ldquo;probability&rdquo; when you mean &ldquo;density&rdquo;</b>;
 \(P(x=c)=0\) for any continuous variable.</li>
<li><b>WaveNet second tap at \(t-1\)</b> when \(d=2\), or forgetting the zero
 padding at \(t\le d\).</li>
<li><b>Multiplying when you should divide</b> by the Jacobian determinant &mdash;
 state which direction you are using.</li>
<li><b>Computing the off-diagonal of a coupling Jacobian.</b> Triangular: you never
 need it.</li>
</ol></div>

<h2 id="sources">What was in the folder</h2>
<p>Seven documents, all read and cross-checked:</p>
<table>
<tr><th>File</th><th>What it is</th><th>Used for</th></tr>
<tr><td>EC-2 SET 1, 21-06-2026</td><td>2025&ndash;26 midsem, closed book, 30%</td><td>Q1&ndash;Q4 across U2, U3, U4, U6, U7, flows</td></tr>
<tr><td>EC-2 SET 2, 21-06-2026</td><td>Same paper, second set</td><td>The same six slots with new numbers</td></tr>
<tr><td>EC-3 SET 1 and SET 2, 06-09-2026</td><td>Comprehensive, open book, 40%</td><td>Mostly post-midsem (GANs, EBM, diffusion, VQ-VAE) &mdash; outside these eight chapters</td></tr>
<tr><td>ZG513 EC-2M SEM 2 2024&ndash;25</td><td>Makeup paper with solutions</td><td>Sparse AE, RealNVP, PCA complexity, MADE, PixelCNN</td></tr>
<tr><td>ZG513 EC-2R SEM 2 2024&ndash;25</td><td>Regular paper with solutions</td><td>AE backprop, Laplace, determinants, invertibility</td></tr>
<tr><td>ZG513 EC-2R SEM 1 2024&ndash;25</td><td>Regular paper with solutions</td><td>Transposed convolution, L2 autoencoder, Laplace, MADE masks</td></tr>
</table>
<div class="box key"><span class="tag">A note on the 2024&ndash;25 papers</span>
<p>Those three carry the course code <b>AIMLCLZG513, &ldquo;Advanced Deep
Learning&rdquo;</b>, not ZG533. The syllabus overlaps almost completely with your
eight chapters &mdash; autoencoders, sparse autoencoders, PCA variants, MADE,
PixelCNN, WaveNet, flows &mdash; so the questions have been sorted into the same
chapters. Two tables and several formulas in those files existed only as embedded
images; they were recovered from the document containers and are reproduced on the
chapter pages.</p></div>
<div class="box pat"><span class="tag">On the EC-3 compre papers</span>
<p>The two comprehensive papers cover DCGAN parameter counting, WGAN clipping,
energy-based models, diffusion and DDIM, VQ-VAE with PixelCNN, and word2vec
parameter counting. Only the last is close to anything in U1&ndash;U8, and none of
it is midsem material, so it is not split into these pages. If your exam is the
comprehensive rather than the midsem, say so and those can be worked too.</p></div>
'''
