TITLE = "U2 &middot; Principal Component Analysis &mdash; practice"
NAV = [('h','On this page'),
       ('a','Refresher: the recipe','rec',''),
       ('h','Questions'),
       ('a','Q1 &middot; Eigen-decomposition, clean case','q1','5'),
       ('a','Q2 &middot; The same question, ugly matrix','q2','5'),
       ('a','Q3 &middot; Incremental PCA, drawbacks','q3','2'),
       ('h','Last look'),
       ('a','What to carry into the exam','close','')]

BODY = r'''
<h1>U2 &middot; PCA, by hand</h1>
<p class="lede">Every midsem paper in this folder opens with the same question:
here is a covariance matrix, find the principal components, say how much variance
two of them keep, project a point. It is worth 5 of 30 marks and it is the most
mechanical question on the paper.</p>

<div class="box pat"><span class="tag">Study this chapter first, then come here</span>
<p>The walkthroughs assume you have read the U2 companion. They are revision and
drill, not a first encounter. Attempt each question on paper before opening the
answer &mdash; the reveal is there so you can check your arithmetic, not replace it.</p></div>

<h2 id="rec">Refresher &mdash; the five-step recipe</h2>
<div class="box refresh"><span class="tag">The whole method</span>
<ol>
<li><b>Centre the data</b> (subtract the mean). If the question hands you a
 covariance matrix, this is already done &mdash; it says &ldquo;centered&rdquo; for
 exactly that reason.</li>
<li><b>Form the covariance matrix</b> \(\Sigma=\frac{1}{N}X_c^\top X_c\).</li>
<li><b>Solve \(\det(\Sigma-\lambda I)=0\)</b> for the eigenvalues.</li>
<li><b>For each \(\lambda\), solve \((\Sigma-\lambda I)v=0\)</b> and normalise
 \(v\) to unit length. That normalisation is worth marks on its own.</li>
<li><b>Sort by \(\lambda\) descending.</b> PC1 is the eigenvector of the
 <i>largest</i> eigenvalue.</li>
</ol>
<p>Two facts make this self-checking:</p>
<p>$$\sum_i \lambda_i = \operatorname{tr}(\Sigma), \qquad \prod_i \lambda_i = \det(\Sigma)$$</p>
<p>The eigenvalue <b>is</b> the variance along its own component, so the fraction of
variance kept by the top \(k\) is</p>
<p>$$\frac{\lambda_1+\cdots+\lambda_k}{\lambda_1+\cdots+\lambda_d}
   =\frac{\lambda_1+\cdots+\lambda_k}{\operatorname{tr}(\Sigma)}$$</p>
<p>and the <b>score</b> of a centred point \(x\) on a component is just the dot
product \(x^\top v\) &mdash; a projection onto a unit vector, nothing more.</p>
</div>

<svg viewBox="0 0 740 250" role="img" aria-label="Covariance matrix to eigenvalues to components to scores">
<rect x="0" y="0" width="740" height="250" fill="#0d1626" rx="12"/>
<rect x="24" y="52" width="140" height="74" rx="10" fill="#111c30" stroke="#6aa6ff" stroke-width="1.6"/>
<text x="94" y="76" fill="#6aa6ff" font-size="12.5" font-weight="700" text-anchor="middle" font-family="system-ui">&#931;  (d&#215;d)</text>
<text x="94" y="96" fill="#8fa3c8" font-size="11" text-anchor="middle" font-family="system-ui">symmetric,</text>
<text x="94" y="111" fill="#8fa3c8" font-size="11" text-anchor="middle" font-family="system-ui">from centred data</text>
<path d="M170 89 L210 89" stroke="#38f0d8" stroke-width="2" marker-end="url(#a1)"/>
<text x="190" y="80" fill="#38f0d8" font-size="10.5" text-anchor="middle" font-family="system-ui">det(&#931;-&#955;I)=0</text>
<rect x="216" y="52" width="140" height="74" rx="10" fill="#111c30" stroke="#ffb454" stroke-width="1.6"/>
<text x="286" y="76" fill="#ffb454" font-size="12.5" font-weight="700" text-anchor="middle" font-family="system-ui">&#955;&#8321; &#8805; &#955;&#8322; &#8805; &#955;&#8323;</text>
<text x="286" y="96" fill="#8fa3c8" font-size="11" text-anchor="middle" font-family="system-ui">variance along</text>
<text x="286" y="111" fill="#8fa3c8" font-size="11" text-anchor="middle" font-family="system-ui">each component</text>
<path d="M362 89 L402 89" stroke="#38f0d8" stroke-width="2" marker-end="url(#a1)"/>
<text x="382" y="80" fill="#38f0d8" font-size="10.5" text-anchor="middle" font-family="system-ui">(&#931;-&#955;I)v=0</text>
<rect x="408" y="52" width="140" height="74" rx="10" fill="#111c30" stroke="#62e88a" stroke-width="1.6"/>
<text x="478" y="76" fill="#62e88a" font-size="12.5" font-weight="700" text-anchor="middle" font-family="system-ui">v&#8321; v&#8322; v&#8323;</text>
<text x="478" y="96" fill="#8fa3c8" font-size="11" text-anchor="middle" font-family="system-ui">NORMALISE each</text>
<text x="478" y="111" fill="#8fa3c8" font-size="11" text-anchor="middle" font-family="system-ui">to unit length</text>
<path d="M554 89 L594 89" stroke="#38f0d8" stroke-width="2" marker-end="url(#a1)"/>
<rect x="600" y="52" width="118" height="74" rx="10" fill="#111c30" stroke="#b088ff" stroke-width="1.6"/>
<text x="659" y="76" fill="#b088ff" font-size="12.5" font-weight="700" text-anchor="middle" font-family="system-ui">score</text>
<text x="659" y="98" fill="#dce9ff" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">x &#183; v&#8321;</text>
<text x="659" y="113" fill="#8fa3c8" font-size="10.5" text-anchor="middle" font-family="system-ui">one number</text>
<rect x="24" y="158" width="694" height="66" rx="10" fill="#0a1322" stroke="#22304d"/>
<text x="44" y="180" fill="#38f0d8" font-size="11.5" font-weight="700" font-family="system-ui">Two free checks, every time:</text>
<text x="44" y="199" fill="#dce9ff" font-size="11.5" font-family="system-ui">&#8721;&#955;&#7522; = trace(&#931;) = the sum of the diagonal &#8212; if it does not match, an eigenvalue is wrong.</text>
<text x="44" y="216" fill="#dce9ff" font-size="11.5" font-family="system-ui">&#928;&#955;&#7522; = det(&#931;).  And eigenvectors of a symmetric &#931; are mutually perpendicular: v&#7522; &#183; v&#11388; = 0.</text>
<defs><marker id="a1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
<path d="M0 0 L8 4 L0 8 z" fill="#38f0d8"/></marker></defs>
</svg>

<div class="qhead" id="q1"><span class="num">Q1</span>
 <h2 style="margin:0;border:0;padding:0">Eigen-decomposition &mdash; the clean case</h2>
 <span class="marks">3+1+1 = 5 marks</span></div>
<p class="src">EC-2 2025&ndash;26, SET 1, Q1A. Closed book.</p>

<div class="box q"><span class="tag">Question</span>
<p>A robotics company collects data from sensors on an autonomous mobile robot.
This centred (zero-mean) covariance matrix was computed from a large dataset,
where \(x_1\) is the LiDAR feature score, \(x_2\) the camera feature score and
\(x_3\) the IMU feature score:</p>
<p>$$\Sigma=\begin{bmatrix}4&2&0\\2&4&0\\0&0&1\end{bmatrix}$$</p>
<p><b>(i)</b> Compute the normalised eigenvectors and identify PC1, PC2, PC3. <b>[3]</b><br>
<b>(ii)</b> If only the first two principal components are retained, how much
variance is preserved? <b>[1]</b><br>
<b>(iii)</b> A new centred observation is \(x=[3\;\;1\;\;2]^\top\). Project it onto
the first principal component and compute its PCA score. <b>[1]</b></p>
</div>

<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<h4>Read the structure before you compute</h4>
<p>The matrix is <b>block diagonal</b>: \(x_3\) has zero covariance with both
\(x_1\) and \(x_2\). So \(x_3\) is already decoupled &mdash; \([0,0,1]^\top\) is an
eigenvector by inspection, with eigenvalue 1. That leaves a \(2\times2\) problem.
Spotting this turns a cubic into a quadratic.</p>
<h4>(i) Eigenvalues</h4>
<div class="calc">det(&#931; - &#955;I) = 0

| 4-&#955;   2     0  |
|  2   4-&#955;   0  |  =  (1-&#955;) &#183; [ (4-&#955;)&#178; - 4 ]   <span class="c">(expand along the last row)</span>
|  0    0    1-&#955;|

(4-&#955;)&#178; - 4 = 0   &#8594;   (4-&#955;)&#178; = 4   &#8594;   4-&#955; = &#177;2   &#8594;   &#955; = 2 or 6

<b>&#955;&#8321; = 6,  &#955;&#8322; = 2,  &#955;&#8323; = 1</b>

<span class="c">check: 6 + 2 + 1 = 9 = trace(&#931;) = 4 + 4 + 1  &#10003;</span>
<span class="c">check: 6 &#215; 2 &#215; 1 = 12 = det(&#931;)                &#10003;</span></div>
<h4>(i) Eigenvectors, normalised</h4>
<div class="calc"><b>&#955; = 6:</b>  (&#931; - 6I)v = 0
  [-2  2  0][v&#8321;]       -2v&#8321; + 2v&#8322; = 0  &#8594;  v&#8321; = v&#8322;
  [ 2 -2  0][v&#8322;] = 0                      -5v&#8323; = 0  &#8594;  v&#8323; = 0
  [ 0  0 -5][v&#8323;]
  v = [1, 1, 0]   &#8594;  |v| = sqrt(2)  &#8594;  <b>PC1 = [1/&#8730;2, 1/&#8730;2, 0] = [0.7071, 0.7071, 0]</b>

<b>&#955; = 2:</b>  (&#931; - 2I)v = 0
  [ 2  2  0]                        2v&#8321; + 2v&#8322; = 0  &#8594;  v&#8321; = -v&#8322;
  [ 2  2  0]                        -v&#8323; = 0        &#8594;  v&#8323; = 0
  [ 0  0 -1]
  v = [1, -1, 0]  &#8594;  <b>PC2 = [1/&#8730;2, -1/&#8730;2, 0] = [0.7071, -0.7071, 0]</b>

<b>&#955; = 1:</b>  by inspection  <b>PC3 = [0, 0, 1]</b>

<span class="c">check orthogonality: PC1&#183;PC2 = 0.5 - 0.5 + 0 = 0  &#10003;   PC1&#183;PC3 = 0  &#10003;</span></div>
<p><b>In words:</b> PC1 is the direction in which LiDAR and camera move
<i>together</i> &mdash; the shared signal, carrying variance 6. PC2 is the
direction in which they <i>disagree</i>, variance 2. PC3 is the IMU on its own,
variance 1. That is a genuinely interpretable answer and costs one sentence.</p>
<h4>(ii) Variance preserved by PC1 and PC2</h4>
<div class="calc">total variance = &#955;&#8321; + &#955;&#8322; + &#955;&#8323; = 6 + 2 + 1 = 9

preserved = (&#955;&#8321; + &#955;&#8322;) / total = (6 + 2) / 9 = 8/9 = <b>0.8889 = 88.89%</b>

discarded = &#955;&#8323; / 9 = 1/9 = 11.11%</div>
<h4>(iii) The PCA score</h4>
<p>The score is the projection of the centred point onto the unit vector PC1 &mdash;
a single dot product. The data is already centred, so no subtraction is needed.</p>
<div class="calc">score = x &#183; PC1 = [3, 1, 2] &#183; [1/&#8730;2, 1/&#8730;2, 0]

      = 3(0.70711) + 1(0.70711) + 2(0)
      = 2.12132 + 0.70711 + 0
      = <b>2.8284</b>      (exactly 4/&#8730;2 = 2&#8730;2)</div>
<div class="box key"><span class="tag">Notice what the third coordinate did</span>
<p>\(x_3=2\) was the second-largest coordinate of the observation and it contributed
<b>nothing</b> to the PC1 score, because PC1 has a zero in that slot. Projection
keeps only the part of the point lying along the component. This is the same idea
as a term with zero weight in any linear model &mdash; worth one line in the answer.</p></div>
<div class="box trap"><span class="tag">Where marks go missing</span>
<ul>
<li><b>Not normalising.</b> \([1,1,0]\) is an eigenvector; it is not a principal
 component until you divide by \(\sqrt2\). The question says &ldquo;normalised&rdquo;.</li>
<li><b>Ordering by the order you found them</b> rather than by \(\lambda\)
 descending. PC1 is always the largest eigenvalue.</li>
<li><b>Dividing the score by something.</b> The score is a plain dot product.
 There is no normalisation of \(x\), no division by \(\lambda\).</li>
<li><b>Reporting variance as \(\lambda_1/\lambda_3\)</b> or some other ratio. It is
 the eigenvalue sum over the <i>trace</i>.</li>
<li><b>Sign.</b> \(-\)PC1 is equally valid; eigenvectors are defined up to sign.
 Say so if you like, and keep your choice consistent into part (iii).</li>
</ul></div>
</div></details>

<div class="qhead" id="q2"><span class="num">Q2</span>
 <h2 style="margin:0;border:0;padding:0">The same question with an ugly matrix</h2>
 <span class="marks">3+1+1 = 5 marks</span></div>
<p class="src">EC-2 2025&ndash;26, SET 2, Q1A. Same wording, different numbers &mdash;
and the numbers do not cooperate.</p>

<div class="box q"><span class="tag">Question</span>
<p>$$\Sigma=\begin{bmatrix}6&2&1\\2&5&2\\1&2&4\end{bmatrix}$$</p>
<p>Same three parts; the observation is \(x=[2\;\;3\;\;1]^\top\).</p>
</div>

<details class="ans"><summary>Reveal the worked answer &mdash; and read the warning</summary><div class="ansbody">
<div class="box trap"><span class="tag">This one does not factor &mdash; know that before you spend ten minutes</span>
<p>The characteristic polynomial is</p>
<p>$$\lambda^3-15\lambda^2+65\lambda-83=0$$</p>
<p>and it has <b>no rational roots</b>. The eigenvalues are
\(\lambda_1=8.5047\), \(\lambda_2=4.1354\), \(\lambda_3=2.3600\) &mdash; irrational
numbers you cannot reach by hand in a closed-book exam.</p>
<p>I checked the matrix against the original paper's image; it is transcribed
correctly. So either the paper expected a calculator, or the intended matrix had a
typo. <b>Either way, here is what to do in the exam:</b> derive the characteristic
polynomial, state it, verify it with the trace and determinant checks, and say in
one line that the roots are irrational and would be obtained numerically. That is
the method, and the method is what carries the marks.</p></div>
<h4>Setting up the cubic &mdash; do this much, it is most of the credit</h4>
<div class="calc">det(&#931; - &#955;I) = 0

| 6-&#955;   2    1  |
|  2   5-&#955;   2  |
|  1    2   4-&#955;|

Expanding along the first row:

(6-&#955;)[(5-&#955;)(4-&#955;) - 4] - 2[2(4-&#955;) - 2] + 1[4 - (5-&#955;)]

(5-&#955;)(4-&#955;) - 4 = &#955;&#178; - 9&#955; + 20 - 4 = &#955;&#178; - 9&#955; + 16
2(4-&#955;) - 2      = 6 - 2&#955;
4 - (5-&#955;)       = &#955; - 1

= (6-&#955;)(&#955;&#178; - 9&#955; + 16) - 2(6 - 2&#955;) + (&#955; - 1)
= (6&#955;&#178; - 54&#955; + 96 - &#955;&#179; + 9&#955;&#178; - 16&#955;) - 12 + 4&#955; + &#955; - 1
= -&#955;&#179; + 15&#955;&#178; - 65&#955; + 83

<b>&#955;&#179; - 15&#955;&#178; + 65&#955; - 83 = 0</b>

<span class="c">check: sum of roots = 15 = trace(&#931;) = 6+5+4  &#10003;</span>
<span class="c">check: product of roots = 83 = det(&#931;)        &#10003;</span>
<span class="c">rational root test: candidates &#177;1, &#177;83 (83 is prime).</span>
<span class="c">  &#955;=1: 1-15+65-83 = -32 &#8800; 0.   So no rational root exists.</span></div>
<h4>The numbers, for checking your own work</h4>
<table>
<tr><th></th><th>\(\lambda\)</th><th>eigenvector (unit)</th><th>share of variance</th></tr>
<tr class="hi"><td>PC1</td><td>8.5047</td><td>[0.6626, 0.6189, 0.4219]</td><td>56.70%</td></tr>
<tr><td>PC2</td><td>4.1354</td><td>[0.7285, &minus;0.4018, &minus;0.5548]</td><td>27.57%</td></tr>
<tr><td>PC3</td><td>2.3600</td><td>[0.1738, &minus;0.6749, 0.7171]</td><td>15.73%</td></tr>
</table>
<div class="calc">(ii) variance kept by PC1 + PC2
   = (8.5047 + 4.1354) / 15 = 12.6401 / 15 = <b>0.8427 = 84.27%</b>
   <span class="c">(the trace is 15, so you can write the denominator down immediately)</span>

(iii) score = x &#183; PC1 = [2, 3, 1] &#183; [0.6626, 0.6189, 0.4219]
    = 1.3252 + 1.8567 + 0.4219
    = <b>3.6037</b></div>
<div class="box key"><span class="tag">The transferable lesson</span>
<p>Notice that <b>part (ii) never needed the eigenvectors</b>, and the denominator
never needed the eigenvalues &mdash; it is the trace, readable off the diagonal in
two seconds. When a question like this stalls, <b>do the parts that do not depend
on the stuck step.</b> Write &ldquo;total variance = trace = 15&rdquo; and you have
banked something even if the cubic defeats you.</p></div>
</div></details>

<div class="qhead" id="q3"><span class="num">Q3</span>
 <h2 style="margin:0;border:0;padding:0">Incremental PCA &mdash; two disadvantages</h2>
 <span class="marks">2 marks</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 1, Q4B (final part).</p>
<div class="box q"><span class="tag">Question</span>
<p>What are two disadvantages of incremental PCA?</p></div>
<details class="ans"><summary>Reveal the model answer</summary><div class="ansbody">
<p>Incremental PCA processes the data in mini-batches, updating its estimate of the
components as it goes, instead of loading the whole dataset and doing one
eigen-decomposition. That buys memory; here is what it costs.</p>
<ol>
<li><b>The solution is approximate, and order-dependent.</b> It never sees the full
 covariance matrix, so the components it converges to are an approximation of the
 exact ones, and the result can depend on the order the batches arrive in and on
 the batch size. Batch PCA on the same data gives the exact answer.</li>
<li><b>Accumulated numerical error / sensitivity to batch size.</b> Each update
 perturbs the previous estimate, so round-off accumulates over many batches; too
 small a batch gives unstable, noisy components (a batch must hold at least as
 many samples as the number of components you want).</li>
</ol>
<p>Two more if you need them: you must <b>fix the number of components in advance</b>
(you cannot decide afterwards by looking at the full spectrum, as you can with the
explained-variance curve), and it is <b>slower in wall-clock terms on data that
does fit in memory</b>, because of the repeated update passes.</p>
<div class="box key"><span class="tag">The contrast the examiner wants</span>
<p>Pair the disadvantage with what it buys: <i>incremental PCA trades exactness for
the ability to run on data that does not fit in memory, and on streams.</i> One
sentence of that shape shows you know why anyone uses it.</p></div>
</div></details>

<h2 id="close">What to carry into the exam</h2>
<div class="box key"><span class="tag">U2 in six lines</span>
<ul>
<li>\(\sum\lambda_i=\operatorname{tr}(\Sigma)\) &mdash; free, instant, and it is the
 denominator of every &ldquo;variance retained&rdquo; part.</li>
<li>Eigenvalue = variance along that component. That one sentence answers most
 conceptual sub-parts.</li>
<li><b>Normalise the eigenvectors.</b> Every time.</li>
<li>Score = \(x^\top v\). A dot product, nothing else.</li>
<li>Look for block structure or repeated rows before expanding a determinant.</li>
<li>Eigenvectors of a symmetric matrix are orthogonal &mdash; a free check on your
 answer.</li>
</ul></div>
<div class="box pat"><span class="tag">Make your own variants</span>
<p>Take \(\Sigma=\begin{bmatrix}a&b&0\\b&a&0\\0&0&c\end{bmatrix}\). Its eigenvalues
are always \(a+b\), \(a-b\) and \(c\), with the same three eigenvectors as Q1.
Pick any \(a,b,c\) and you have a fresh question with clean numbers &mdash; which
is almost certainly how Q1 was written.</p></div>
'''
