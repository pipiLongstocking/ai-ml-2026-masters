TITLE = "U1 &middot; The map &mdash; practice"
NAV = [('h','On this page'),
       ('a','What the paper looks like','shape',''),
       ('a','Where each question lives','where',''),
       ('a','The three recurring shapes','shapes',''),
       ('h','Last look'),
       ('a','How to use the next few days','plan','')]

BODY = r'''
<h1>U1 &middot; The map &mdash; and the shape of the paper</h1>
<p class="lede">U1 is the orientation chapter, and it gets the orientation page:
no questions of its own, but the layout of every paper in the folder and a route
through the other six chapters.</p>

<h2 id="shape">What the midsem paper looks like</h2>
<p>Four papers sit in your folder. The two 2025&ndash;26 midsem sets share an
identical skeleton &mdash; same questions, same mark split, different numbers:</p>
<table>
<tr><th>Q</th><th>Marks</th><th>Topic</th><th>Chapter</th><th>Type</th></tr>
<tr><td class="u">Q1A</td><td>3+1+1</td><td>Eigen-decomposition, variance retained, projection</td><td>U2</td><td>numerical</td></tr>
<tr><td class="u">Q1B</td><td>3</td><td>Complexity of standard / randomized / kernel PCA</td><td>U3</td><td>recall</td></tr>
<tr><td class="u">Q2</td><td>5+1</td><td>Laplace MLE, then a density value</td><td>U6</td><td>numerical</td></tr>
<tr><td class="u">Q3A</td><td>4</td><td>Linear autoencoder, tied weights</td><td>U4</td><td>numerical</td></tr>
<tr><td class="u">Q3B</td><td>4+2</td><td>RealNVP coupling, latent density, data likelihood</td><td class="u" style="color:#ff6b81">none</td><td>numerical</td></tr>
<tr><td class="u">Q4</td><td>3+1+2</td><td>WaveNet causal dilated convolution</td><td>U7</td><td>numerical</td></tr>
</table>
<p>The 2024&ndash;25 papers (course code ZG513, &ldquo;Advanced Deep Learning&rdquo;)
cover the same ground with a different split: more weight on autoencoder backprop
and sparse autoencoders, and a nine-mark block on flows and linear algebra.</p>

<div class="box key"><span class="tag">Three things the table tells you</span>
<ol>
<li><b>About 24 of 30 marks are numerical.</b> This is a calculation paper, not an
 essay paper. Drill the arithmetic.</li>
<li><b>Every chapter from U2 to U7 appears, and U1 does not</b> &mdash; except as
 the vocabulary everything else is phrased in.</li>
<li><b>Six marks sit in flows.</b> Q3B is RealNVP, which is Unit&nbsp;8 &mdash;
 the newest chapter, and the one most likely to be under-revised.</li>
</ol></div>

<div class="box trap"><span class="tag">The six marks you could lose by default</span>
<p>Flows are worth about 22 marks across the four papers, more than any chapter
except autoencoders, and <b>Unit&nbsp;8 is the most recent chapter</b>, so it is
the one you have had least time with. The
<a href="../U8-normalizing-flows/practice.html" style="color:#38f0d8">U8 practice
page</a> is written to be read cold and takes about 40 minutes. If flows are on
your syllabus, that page is the highest-value 40 minutes on this site.</p></div>

<h2 id="where">Where each question lives</h2>
<table>
<tr><th>Chapter</th><th>What is drilled there</th><th>Marks across the papers</th></tr>
<tr><td class="u"><a href="../U2-principal-component-analysis/practice.html" style="color:#38f0d8">U2</a></td>
 <td>Eigen-decomposition by hand, variance retained, PCA scores, incremental PCA</td><td>~12</td></tr>
<tr><td class="u"><a href="../U3-kernel-pca-ica-and-cca/practice.html" style="color:#38f0d8">U3</a></td>
 <td>Complexity of the three PCAs, ICA applications</td><td>~7</td></tr>
<tr><td class="u"><a href="../U4-autoencoders/practice.html" style="color:#38f0d8">U4</a></td>
 <td>Linear AE = PCA, forward/backward by hand, L2 regularisation, transposed convolution</td><td>~20</td></tr>
<tr><td class="u"><a href="../U5-sparse-autoencoders/practice.html" style="color:#38f0d8">U5</a></td>
 <td>The KL sparsity penalty and one full update</td><td>~8</td></tr>
<tr><td class="u"><a href="../U6-likelihood-and-autoregressive/practice.html" style="color:#38f0d8">U6</a></td>
 <td>Laplace MLE (four times), density vs probability</td><td>~18</td></tr>
<tr><td class="u"><a href="../U7-masking-autoregressive/practice.html" style="color:#38f0d8">U7</a></td>
 <td>WaveNet arithmetic, MADE sampling, PixelCNN family, Parallel WaveNet</td><td>~14</td></tr>
<tr class="hi"><td class="u"><a href="../U8-normalizing-flows/practice.html" style="color:#38f0d8">U8</a></td>
 <td>RealNVP coupling, log-det, invertibility, dequantisation &mdash; <b>the newest chapter</b></td><td>~22</td></tr>
</table>

<h2 id="shapes">The three recurring question shapes</h2>
<div class="box pat"><span class="tag">Recognise these and you have seen the paper before</span>
<ol>
<li><b>&ldquo;Here is a matrix, decompose it.&rdquo;</b> PCA, the linear
 autoencoder, and the triangular-determinant question are all the same skill
 wearing different hats. Always: look for structure (block diagonal, triangular,
 \([[a,b],[b,a]]\)) before you expand anything, and always use
 trace = \(\sum\lambda\) as a free check.</li>
<li><b>&ldquo;Push this one input through, then take one step.&rdquo;</b> The
 autoencoder and sparse-autoencoder questions. Always: match the output activation
 to the data type, remember \(\delta_{\text{out}}=o-y\), apply \(\sigma'\) only at
 hidden layers, and remember the target is the input.</li>
<li><b>&ldquo;Estimate the parameters, then evaluate.&rdquo;</b> Laplace MLE, and
 the flow likelihood questions. Always: write the formula before substituting, and
 state which parameterisation or convention you are using.</li>
</ol>
<p>Across all three, the examiner's real question is the same:
<b>do you know which formula applies, and can you say why?</b> Every paper awards
marks for the setup, not only the final number.</p></div>

<div class="box key"><span class="tag">Four conventions to declare, every time</span>
<p>Each of these has cost marks in the papers in this folder, and each costs one
line to protect:</p>
<ul>
<li><b>Covariance: \(1/N\) or \(1/(N-1)\)?</b> Either is fine, stated.
 (Eigen<i>vectors</i> are unaffected, so the main answer survives.)</li>
<li><b>Laplace: \(b\) or \(\sigma\)?</b> The 2025&ndash;26 papers use
 \(\frac{1}{2b}e^{-|x-\mu|/b}\); the 2024&ndash;25 papers use
 \(\frac{1}{\sqrt2\sigma}e^{-\sqrt2|x-\mu|/\sigma}\). They differ by \(\sqrt2\).</li>
<li><b>\(\beta\) in the sparsity penalty</b> is never given. Pick one and say so.</li>
<li><b>Which Jacobian \(|J|\) refers to</b> in a flow question &mdash; forward or
 inverse &mdash; decides whether you multiply or divide.</li>
</ul></div>

<h2 id="plan">How to use the next few days</h2>
<div class="box refresh"><span class="tag">A route, if you want one</span>
<table>
<tr><th>Order</th><th>Chapter</th><th>Why there</th></tr>
<tr><td>1</td><td><b>U2</b> PCA</td><td>Everything else borrows its eigen-decomposition. Shortest path to a confident 5 marks.</td></tr>
<tr><td>2</td><td><b>U4</b> Autoencoders</td><td>The biggest block of marks, and Q1 is just U2 again in disguise.</td></tr>
<tr><td>3</td><td><b>U6</b> Likelihood</td><td>Four papers, one method. Very high marks-per-minute.</td></tr>
<tr><td>4</td><td><b style="color:#ff6b81">U8</b> Flows</td><td>Worth 6 marks on the current paper, and the newest chapter &mdash; so the one you have had least practice with.</td></tr>
<tr><td>5</td><td><b>U7</b> Masking</td><td>Half arithmetic (free marks), half recall.</td></tr>
<tr><td>6</td><td><b>U5</b> Sparse AE</td><td>Needs U4 first; the fiddliest arithmetic on the paper.</td></tr>
<tr><td>7</td><td><b>U3</b> Kernel PCA, ICA</td><td>Pure recall. Twenty minutes, and it is the last thing to read before you go in.</td></tr>
</table>
<p>Each page is built the same way: a refresher, then the questions with the
answers hidden, then pitfalls. <b>Attempt on paper first.</b> The reveal is there
to check your arithmetic, not to replace doing it &mdash; and the arithmetic is
most of this paper.</p></div>
'''
