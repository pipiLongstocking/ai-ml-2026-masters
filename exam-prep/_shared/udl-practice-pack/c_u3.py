TITLE = "U3 &middot; Kernel PCA, ICA and CCA &mdash; practice"
NAV = [('h','On this page'),
       ('a','Refresher: the three methods','rec',''),
       ('h','Questions'),
       ('a','Q1 &middot; Complexity of three PCAs','q1','3'),
       ('a','Q2 &middot; An application of ICA','q2','1'),
       ('h','Last look'),
       ('a','What to carry into the exam','close','')]

BODY = r'''
<h1>U3 &middot; Kernel PCA, ICA and CCA</h1>
<p class="lede">This chapter is examined almost entirely through short recall
questions &mdash; complexity, applications, &ldquo;which method would you use&rdquo;.
Three marks here are cheaper than three marks anywhere else on the paper, provided
you have the table memorised.</p>

<div class="box pat"><span class="tag">Study this chapter first, then come here</span>
<p>Read the U3 companion, then attempt each question before opening the reveal.</p></div>

<h2 id="rec">Refresher &mdash; what each method is for</h2>
<div class="box refresh"><span class="tag">One line each, and the one thing that separates them</span>
<table>
<tr><th>Method</th><th>What it finds</th><th>Criterion</th></tr>
<tr><td><b>PCA</b></td><td>directions of maximum variance in one dataset</td><td>uncorrelated, orthogonal</td></tr>
<tr><td><b>Kernel PCA</b></td><td>the same, but in a non-linear feature space reached through a kernel</td><td>uncorrelated in feature space</td></tr>
<tr><td><b>ICA</b></td><td>directions that are <i>statistically independent</i>, not merely uncorrelated</td><td>maximum non-Gaussianity</td></tr>
<tr><td><b>CCA</b></td><td>pairs of directions, one in each of <i>two</i> datasets, that correlate most strongly</td><td>maximum correlation between views</td></tr>
</table>
<p><b>The distinction that gets examined:</b> uncorrelated means the second moment
\(E[xy]-E[x]E[y]\) vanishes. Independent means the joint density factorises,
\(p(x,y)=p(x)p(y)\) &mdash; a far stronger statement involving <i>all</i> moments.
PCA delivers the first; ICA delivers the second. For Gaussian data they coincide,
which is exactly why ICA cannot separate Gaussian sources.</p>
</div>

<div class="qhead" id="q1"><span class="num">Q1</span>
 <h2 style="margin:0;border:0;padding:0">Computational complexity of three PCAs</h2>
 <span class="marks">3 marks</span></div>
<p class="src">Asked in <b>three separate papers</b>: EC-2 2025&ndash;26 SET 1 Q1B,
SET 2 Q1B, and EC-2 2024&ndash;25 SEM 2 makeup Q3A. If one thing on this page is
guaranteed to appear, it is this.</p>

<div class="box q"><span class="tag">Question</span>
<p>What is the computational complexity of (i) standard PCA, (ii) randomized PCA
and (iii) kernel PCA, for \(N\) training instances of dimension \(d\)?</p>
</div>

<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<h4>The table</h4>
<table>
<tr><th></th><th>Complexity</th><th>Where it comes from</th></tr>
<tr><td><b>Standard PCA</b></td>
 <td>\(O(Nd^2+d^3)\)</td>
 <td>\(O(Nd^2)\) to build the \(d\times d\) covariance matrix, then \(O(d^3)\) to
 eigen-decompose it</td></tr>
<tr><td><b>Randomized PCA</b></td>
 <td>\(O(Nd\,k+ d k^2)\), often quoted \(O(Ndk)\)</td>
 <td>projects onto a random \(k\)-dimensional sketch first, so the expensive
 decomposition is \(k\times k\), not \(d\times d\)</td></tr>
<tr><td><b>Kernel PCA</b></td>
 <td>\(O(N^2d+N^3)\)</td>
 <td>\(O(N^2d)\) to fill the \(N\times N\) kernel matrix, then \(O(N^3)\) to
 decompose it</td></tr>
</table>
<h4>The sentence that earns the mark</h4>
<p><b>Standard PCA scales with the dimension; kernel PCA scales with the number of
samples.</b> That swap is the whole point. Standard PCA eigen-decomposes a
\(d\times d\) covariance matrix, so \(N\) enters only linearly. Kernel PCA never
forms the feature-space covariance at all &mdash; it works with the \(N\times N\)
Gram matrix &mdash; so \(N\) now sits in the cubic term.</p>
<div class="box key"><span class="tag">The practical consequence, worth stating</span>
<ul>
<li><b>\(N\) large, \(d\) small</b> (a million rows, 20 features): standard PCA is
 comfortable; kernel PCA is hopeless &mdash; a million-by-million Gram matrix.</li>
<li><b>\(d\) large, \(N\) small</b> (500 images, 10 000 pixels each): kernel PCA,
 or the dual/Gram formulation of ordinary PCA, is the cheaper route.</li>
<li><b>Both large:</b> randomized PCA, which is linear in both \(N\) and \(d\) for
 fixed \(k\), and is why scikit-learn uses it by default on big inputs.</li>
</ul></div>
<div class="box trap"><span class="tag">Watch the variable</span>
<p>The commonest error is writing \(O(d^3)\) for kernel PCA out of habit. Kernel
PCA has <b>no \(d^3\) term at all</b> &mdash; \(d\) appears only inside the kernel
evaluations, \(O(N^2d)\). If your three answers do not have \(N\) and \(d\) playing
visibly different roles, re-check.</p>
<p>Also: some textbooks quote standard PCA as \(O(\min(N,d)^3)\) for the
decomposition, because you can work with whichever of \(X^\top X\) or \(XX^\top\)
is smaller. Quoting that as well shows you understand where the cubic comes from.</p></div>
</div></details>

<div class="qhead" id="q2"><span class="num">Q2</span>
 <h2 style="margin:0;border:0;padding:0">An application of ICA</h2>
 <span class="marks">1 mark</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 2 makeup, Q3B.</p>
<div class="box q"><span class="tag">Question</span>
<p>What is one application of independent component analysis (ICA)?</p></div>
<details class="ans"><summary>Reveal the model answer</summary><div class="ansbody">
<p><b>Blind source separation</b> &mdash; the cocktail-party problem. Several
microphones each record a different mixture of several speakers; ICA recovers the
individual voices without knowing anything about the mixing.</p>
<p>The official solution sheet accepts the two-word answer &ldquo;signal
separation&rdquo;. One extra clause makes it safe:</p>
<div class="box key"><span class="tag">A one-sentence answer that cannot be marked down</span>
<p>&ldquo;Blind source separation &mdash; for example separating mixed audio signals
recorded by several microphones, or removing eye-blink and heartbeat artefacts
from EEG recordings &mdash; because the underlying sources are statistically
independent and non-Gaussian, which is exactly what ICA assumes.&rdquo;</p></div>
<p>Other acceptable applications: artefact removal in EEG/MEG and fMRI, separating
overlapping sources in financial time series, and feature extraction where the
components should be independent rather than merely uncorrelated.</p>
<div class="box trap"><span class="tag">The follow-up they may ask</span>
<p><b>Why can ICA not separate Gaussian sources?</b> Because a sum of independent
Gaussians is Gaussian, and a rotation of independent standard Gaussians is again
independent standard Gaussians &mdash; the mixing direction leaves no fingerprint
in the distribution, so it cannot be recovered. ICA works by finding the most
<i>non</i>-Gaussian projections; with Gaussian sources there is no such signal.</p></div>
</div></details>

<h2 id="close">What to carry into the exam</h2>
<div class="box key"><span class="tag">U3 in five lines</span>
<ul>
<li>Standard PCA \(O(Nd^2+d^3)\) &mdash; cubic in <b>dimension</b>.</li>
<li>Kernel PCA \(O(N^2d+N^3)\) &mdash; cubic in <b>samples</b>.</li>
<li>Randomized PCA \(O(Ndk)\) &mdash; linear in both, for a fixed sketch size \(k\).</li>
<li>PCA gives uncorrelated; ICA gives independent; CCA correlates <i>two</i> views.</li>
<li>ICA needs non-Gaussian sources, and its classic use is blind source separation.</li>
</ul></div>
'''
