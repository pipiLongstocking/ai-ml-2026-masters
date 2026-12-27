TITLE = "U6 &middot; Likelihood and autoregressive models &mdash; practice"
NAV = [('h','On this page'),
       ('a','Refresher: MLE in three steps','rec',''),
       ('h','Questions'),
       ('a','Q1 &middot; Laplace MLE, set 1','q1','6'),
       ('a','Q2 &middot; Laplace MLE, set 2','q2','6'),
       ('a','Q3 &middot; The other parameterisation','q3','5'),
       ('a','Q4 &middot; P(x = 0) for a density','q4','1'),
       ('h','Last look'),
       ('a','What to carry into the exam','close','')]

BODY = r'''
<h1>U6 &middot; Maximum likelihood, by hand</h1>
<p class="lede">The Laplace MLE question has appeared in <b>four</b> of the papers
in this folder. It is six marks, it is entirely mechanical once you know the two
estimators, and it contains one genuine derivation that is worth understanding
rather than memorising: why the location estimate is the <b>median</b> and not the
mean.</p>

<div class="box pat"><span class="tag">Study this chapter first, then come here</span>
<p>Read the U6 companion, then attempt each question before revealing.</p></div>

<h2 id="rec">Refresher &mdash; MLE in three steps, and the Laplace result</h2>
<div class="box refresh"><span class="tag">The procedure</span>
<ol>
<li><b>Write the likelihood</b> &mdash; the product of the density at each
 observation, \(L(\theta)=\prod_i f(x_i\mid\theta)\).</li>
<li><b>Take the log.</b> Products become sums; the maximum does not move, because
 \(\ln\) is strictly increasing.</li>
<li><b>Differentiate, set to zero, solve.</b> One equation per parameter.</li>
</ol>
</div>
<div class="box refresh"><span class="tag">The Laplace distribution, and why the median appears</span>
<p>$$f(x\mid\mu,b)=\frac{1}{2b}\exp\!\left(-\frac{|x-\mu|}{b}\right),\qquad b>0$$</p>
<p>$$\ln L=-n\ln(2b)-\frac{1}{b}\sum_{i=1}^{n}|x_i-\mu|$$</p>
<p><b>For \(\mu\):</b> only the sum matters, and \(b>0\), so maximising \(\ln L\)
means <b>minimising \(\sum_i|x_i-\mu|\)</b> &mdash; the sum of absolute deviations.
Differentiate and each term contributes \(\pm1\) depending on which side of \(\mu\)
the point lies; the total is zero exactly when as many points sit above \(\mu\) as
below. That is the definition of the <b>median</b>.</p>
<p><b>For \(b\):</b> differentiate with respect to \(b\),</p>
<p>$$\frac{\partial\ln L}{\partial b}=-\frac{n}{b}+\frac{1}{b^2}\sum_i|x_i-\mu|=0
\;\Longrightarrow\;
\boxed{\;\hat b=\frac{1}{n}\sum_i|x_i-\hat\mu|\;}$$</p>
<p>the <b>mean absolute deviation about the median</b>.</p>
<div class="box key" style="margin-bottom:0"><span class="tag">The contrast worth one sentence of your answer</span>
<p>The Gaussian has \((x-\mu)^2\) in its exponent, so its MLE minimises squared
deviations and gives the <b>mean</b>. The Laplace has \(|x-\mu|\), so it minimises
absolute deviations and gives the <b>median</b>. That is why Laplace noise models
are robust to outliers &mdash; a single wild reading moves a median far less than
it moves a mean.</p></div>
</div>

<svg viewBox="0 0 740 236" role="img" aria-label="Gaussian gives the mean, Laplace gives the median">
<rect x="0" y="0" width="740" height="236" fill="#0d1626" rx="12"/>
<text x="186" y="26" fill="#6aa6ff" font-size="13" font-weight="700" text-anchor="middle" font-family="system-ui">GAUSSIAN  &#8212;  exp(-(x-&#956;)&#178;/2&#963;&#178;)</text>
<path d="M56 150 Q116 46 176 150" stroke="#6aa6ff" stroke-width="2.4" fill="none"/>
<path d="M176 150 Q236 46 296 150" stroke="#6aa6ff" stroke-width="2.4" fill="none" opacity="0"/>
<path d="M56 150 C96 150 136 50 176 50 C216 50 256 150 296 150" stroke="#6aa6ff" stroke-width="2.4" fill="none"/>
<line x1="46" y1="150" x2="306" y2="150" stroke="#2e3f5e" stroke-width="1.2"/>
<line x1="176" y1="50" x2="176" y2="158" stroke="#38f0d8" stroke-width="1.6" stroke-dasharray="4 3"/>
<text x="176" y="174" fill="#38f0d8" font-size="11.5" text-anchor="middle" font-family="system-ui">&#956;&#770; = MEAN</text>
<text x="176" y="200" fill="#8fa3c8" font-size="11" text-anchor="middle" font-family="system-ui">minimises &#931;(x&#7522;-&#956;)&#178;</text>
<text x="176" y="217" fill="#8fa3c8" font-size="11" text-anchor="middle" font-family="system-ui">smooth peak</text>
<line x1="372" y1="18" x2="372" y2="222" stroke="#22304d" stroke-width="1.4" stroke-dasharray="5 5"/>
<text x="556" y="26" fill="#ffb454" font-size="13" font-weight="700" text-anchor="middle" font-family="system-ui">LAPLACE  &#8212;  exp(-|x-&#956;|/b)</text>
<line x1="426" y1="150" x2="556" y2="50" stroke="#ffb454" stroke-width="2.4"/>
<line x1="556" y1="50" x2="686" y2="150" stroke="#ffb454" stroke-width="2.4"/>
<line x1="416" y1="150" x2="696" y2="150" stroke="#2e3f5e" stroke-width="1.2"/>
<line x1="556" y1="50" x2="556" y2="158" stroke="#38f0d8" stroke-width="1.6" stroke-dasharray="4 3"/>
<circle cx="556" cy="50" r="4" fill="#ff6b81"/>
<text x="556" y="174" fill="#38f0d8" font-size="11.5" text-anchor="middle" font-family="system-ui">&#956;&#770; = MEDIAN</text>
<text x="556" y="200" fill="#8fa3c8" font-size="11" text-anchor="middle" font-family="system-ui">minimises &#931;|x&#7522;-&#956;|</text>
<text x="556" y="217" fill="#ff6b81" font-size="11" text-anchor="middle" font-family="system-ui">sharp kink at the peak</text>
</svg>

<div class="qhead" id="q1"><span class="num">Q1</span>
 <h2 style="margin:0;border:0;padding:0">Laplace MLE &mdash; SET 1</h2>
 <span class="marks">5+1 = 6 marks</span></div>
<p class="src">EC-2 2025&ndash;26 SET 1, Q2.</p>
<div class="box q"><span class="tag">Question</span>
<p>A force sensor in a robotic gripper produces measurement errors modelled by a
Laplace distribution with unknown location \(\mu\) and unknown scale \(b\):</p>
<p>$$f(x\mid\mu,b)=\frac{1}{2b}\exp\!\left(-\frac{|x-\mu|}{b}\right),\quad b>0$$</p>
<p>Errors in newtons: \(X=\{2,3,5,8,10\}\), i.i.d.</p>
<p><b>(i)</b> Estimate the probability distribution \(f(x)\). <b>[5]</b><br>
<b>(ii)</b> Compute the probability density at \(x=6\). <b>[1]</b></p>
</div>
<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<h4>(i) The two estimates</h4>
<div class="calc"><b>Sort first.</b>  X = {2, 3, 5, 8, 10},  n = 5 (odd)

&#956;&#770; = median = the 3rd of 5 values = <b>5</b>

|x&#7522; - 5| :   |2-5| = 3
             |3-5| = 2
             |5-5| = 0
             |8-5| = 3
             |10-5| = 5
             -------------
             sum   = <b>13</b>

b&#770; = (1/n) &#931;|x&#7522; - &#956;&#770;| = 13/5 = <b>2.6</b></div>
<p><b>The fitted distribution:</b></p>
<p>$$\hat f(x)=\frac{1}{2(2.6)}\exp\!\left(-\frac{|x-5|}{2.6}\right)
=\frac{1}{5.2}\exp\!\left(-\frac{|x-5|}{2.6}\right)$$</p>
<h4>(ii) Density at \(x=6\)</h4>
<div class="calc">|6 - 5| = 1

f(6) = (1/5.2) &#183; exp(-1/2.6)
     = 0.192308 &#215; exp(-0.384615)
     = 0.192308 &#215; 0.680712
     = <b>0.13091</b>  N&#8315;&#185;</div>
<div class="box trap"><span class="tag">Say &ldquo;density&rdquo;, not &ldquo;probability&rdquo;</span>
<p>0.1309 is a <b>density</b>, not a probability &mdash; it can exceed 1 for a
narrow distribution, and the probability of any single exact value is zero. If the
question says &ldquo;probability density&rdquo;, use the word density in your
answer. (See Q4 below, which examines exactly this.)</p></div>
</div></details>

<div class="qhead" id="q2"><span class="num">Q2</span>
 <h2 style="margin:0;border:0;padding:0">Laplace MLE &mdash; SET 2</h2>
 <span class="marks">5+1 = 6 marks</span></div>
<p class="src">EC-2 2025&ndash;26 SET 2, Q2. Identical wording, new data.</p>
<div class="box q"><span class="tag">Question</span>
<p>Same distribution. \(X=\{1,4,6,7,12\}\). Estimate \(f(x)\); compute the density
at \(x=8\).</p></div>
<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<div class="calc">X sorted = {1, 4, 6, 7, 12},  n = 5

&#956;&#770; = median = 3rd value = <b>6</b>

|1-6| = 5
|4-6| = 2
|6-6| = 0
|7-6| = 1
|12-6| = 6
--------------
 sum  = <b>14</b>

b&#770; = 14/5 = <b>2.8</b>

f&#770;(x) = 1/(2&#183;2.8) &#183; exp(-|x-6|/2.8) = (1/5.6)&#183;exp(-|x-6|/2.8)

f(8): |8-6| = 2
     = 0.178571 &#215; exp(-2/2.8)
     = 0.178571 &#215; exp(-0.714286)
     = 0.178571 &#215; 0.489542
     = <b>0.08742</b></div>
<div class="box key"><span class="tag">A check you can do in your head</span>
<p>The density at the peak is \(1/(2b)\): here \(1/5.6=0.1786\). Your answer at any
other point <b>must be smaller than that</b>, and must fall as you move away from
\(\mu\). \(0.0874\) at a distance of 2 is about half the peak, which is right for
\(b=2.8\) (the half-life of the exponential is \(b\ln2\approx1.94\)).</p></div>
</div></details>

<div class="qhead" id="q3"><span class="num">Q3</span>
 <h2 style="margin:0;border:0;padding:0">The same distribution, a different parameterisation</h2>
 <span class="marks">2.5+2.5 = 5 marks</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 2 Q2 and SEM 1 Q2. <b>Read the trap box
first</b> &mdash; this is the single most likely way to lose marks in this chapter.</p>
<div class="box q"><span class="tag">Question</span>
<p>Recall that the Laplace distribution is given by</p>
<p>$$f_X(x\mid\mu,\sigma)=\frac{1}{\sqrt2\,\sigma}
\exp\!\left(-\frac{\sqrt2\,|x-\mu|}{\sigma}\right),\quad x\in\mathbb{R}$$</p>
<p>If the data \(\{2,1,0,-1,-3\}\) (SEM 2) or \(\{-2,-1,0,2,3\}\) (SEM 1) are
sampled from it, find the maximum likelihood estimate of \((\mu,\sigma)\).</p></div>
<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<div class="box trap"><span class="tag">Two parameterisations &mdash; know which one you are given</span>
<p>These papers use \(\sigma\), <b>not</b> \(b\):</p>
<table>
<tr><th>Form</th><th>Density</th><th>MLE of the scale</th></tr>
<tr><td>scale \(b\)<br><span style="color:#8fa3c8">(2025&ndash;26 papers)</span></td>
 <td>\(\frac{1}{2b}e^{-|x-\mu|/b}\)</td><td>\(\hat b=\frac1n\sum|x_i-\hat\mu|\)</td></tr>
<tr><td>&ldquo;\(\sigma\)&rdquo; form<br><span style="color:#8fa3c8">(2024&ndash;25 papers)</span></td>
 <td>\(\frac{1}{\sqrt2\sigma}e^{-\sqrt2|x-\mu|/\sigma}\)</td>
 <td>\(\hat\sigma=\sqrt2\cdot\frac1n\sum|x_i-\hat\mu|\)</td></tr>
</table>
<p>Matching the exponents gives \(b=\sigma/\sqrt2\), i.e.
\(\boxed{\sigma=\sqrt2\,b}\). <b>\(\hat\mu\) is the median in both.</b> Only the
scale changes, by a factor of \(\sqrt2\approx1.41421\). Here \(\sigma\) is the
genuine standard deviation of the distribution, which is why it is written that way.</p></div>
<h4>SEM 2 data: \(\{2,1,0,-1,-3\}\)</h4>
<div class="calc">sorted: {-3, -1, 0, 1, 2},  n = 5

&#956;&#770; = median = <b>0</b>

|x&#7522; - 0|:  3, 1, 0, 1, 2   &#8594;  sum = <b>7</b>

MAD = 7/5 = 1.4            <span class="c">(this would be b&#770; in the other form)</span>

&#963;&#770; = &#8730;2 &#215; 1.4 = 1.41421 &#215; 1.4 = <b>1.9799</b>

<b>(&#956;&#770;, &#963;&#770;) = (0, 1.9799)</b></div>
<h4>SEM 1 data: \(\{-2,-1,0,2,3\}\)</h4>
<div class="calc">sorted: {-2, -1, 0, 2, 3},  n = 5

&#956;&#770; = median = <b>0</b>

|x&#7522; - 0|:  2, 1, 0, 2, 3   &#8594;  sum = <b>8</b>

MAD = 8/5 = 1.6

&#963;&#770; = &#8730;2 &#215; 1.6 = <b>2.2627</b>

<b>(&#956;&#770;, &#963;&#770;) = (0, 2.2627)</b></div>
<div class="box key"><span class="tag">How to be safe whichever form appears</span>
<p>Always compute the <b>median</b> and the <b>mean absolute deviation about it</b>
first &mdash; those two numbers are the content of the question. Then read the
density you were given and convert: if the exponent is \(|x-\mu|/\theta\), the
answer is the MAD; if it is \(\sqrt2|x-\mu|/\theta\), multiply by \(\sqrt2\).
<b>Derive the conversion from the exponent in front of the marker</b> rather than
recalling it, and you cannot get it backwards.</p></div>
<div class="box trap"><span class="tag">Even-sized samples</span>
<p>All these datasets have \(n=5\), so the median is a data point. For even \(n\)
the likelihood is <b>flat between the two middle values</b> &mdash; any \(\mu\) in
that interval is an MLE. The convention is the midpoint; say that it is not unique
if it comes up.</p></div>
</div></details>

<div class="qhead" id="q4"><span class="num">Q4</span>
 <h2 style="margin:0;border:0;padding:0">&ldquo;What is the probability of \(x=0\)?&rdquo;</h2>
 <span class="marks">1 mark</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 2 makeup, Q3D.</p>
<div class="box q"><span class="tag">Question</span>
<p>The PDF of a random variable \(x\) is a standard Gaussian. What is the
probability of \(x=0\)?</p></div>
<details class="ans"><summary>Reveal the model answer</summary><div class="ansbody">
<p><b>Zero.</b></p>
<p>For any continuous random variable, the probability of any single exact value
is zero, because probability is the <b>area</b> under the density and the area over
a single point is \(\int_0^0 f(x)\,dx=0\).</p>
<p>What is <i>not</i> zero is the <b>density</b> at that point:</p>
<p>$$f(0)=\frac{1}{\sqrt{2\pi}}e^{0}=\frac{1}{\sqrt{2\pi}}\approx0.3989$$</p>
<p>The trap is answering 0.3989. The question says <i>probability</i>; the answer
is 0. Probability only becomes non-zero over an interval:
\(P(-\epsilon&lt;x&lt;\epsilon)\approx2\epsilon f(0)\).</p>
<div class="box key"><span class="tag">Why this matters beyond the one mark</span>
<p>This is the fact behind <b>dequantisation</b> in flow models, which the same
paper asks about. Image pixels are discrete integers; a continuous density placed
on discrete points can pile unbounded density onto them and drive the likelihood
to infinity. Adding uniform noise in \([0,1)\) spreads each integer over an
interval, where probability is well defined again.</p></div>
</div></details>

<h2 id="close">What to carry into the exam</h2>
<div class="box key"><span class="tag">U6 in six lines</span>
<ul>
<li>Laplace: \(\hat\mu=\) <b>median</b>, \(\hat b=\) mean absolute deviation about
 the median. Gaussian: mean and RMS deviation.</li>
<li>\(|x-\mu|\) in the exponent &rarr; median; \((x-\mu)^2\) &rarr; mean. That is the
 whole reason for the difference.</li>
<li>If the density has \(\sqrt2\) in the exponent, \(\hat\sigma=\sqrt2\times\)MAD.</li>
<li>Sort the data before taking a median. Every time.</li>
<li>Peak density is \(1/(2b)\) &mdash; a free upper bound on your answer.</li>
<li>\(P(x=c)=0\) for any continuous variable; the density there is not.</li>
</ul></div>
<div class="box pat"><span class="tag">Make your own variants</span>
<p>Any odd-sized integer dataset works. Pick five integers, take the middle one as
\(\mu\), and the MAD falls out in one line. To make the arithmetic clean, choose
deviations summing to a multiple of 5.</p></div>
'''
