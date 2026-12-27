TITLE = "U5 &middot; Sparse autoencoders &mdash; practice"
NAV = [('h','On this page'),
       ('a','Refresher: the KL penalty','rec',''),
       ('h','Questions'),
       ('a','Q1 &middot; No sparsity, binary weights','q1','3'),
       ('a','Q2 &middot; One sparse update','q2','5'),
       ('h','Last look'),
       ('a','What to carry into the exam','close','')]

BODY = r'''
<h1>U5 &middot; Sparse autoencoders</h1>
<p class="lede">One question, two halves: first strip the network back to linear
with no penalty and reason about what it must learn, then switch the sparsity
penalty on and push one gradient step through it. The second half is the most
intricate arithmetic in the whole midsem syllabus.</p>

<div class="box pat"><span class="tag">Study this chapter first, then come here</span>
<p>Read the U5 companion &mdash; particularly the worked KL update &mdash; then
attempt these before revealing.</p></div>

<h2 id="rec">Refresher &mdash; what sparsity adds, and where</h2>
<div class="box refresh"><span class="tag">The penalty, and its derivative</span>
<p>A sparse autoencoder wants each hidden unit to be <i>mostly off</i>. Pick a
target average activation \(\rho\) (small, e.g. 0.2). Let \(\hat\rho_j\) be unit
\(j\)'s average activation over the batch. Penalise the gap with a KL divergence
between two Bernoulli distributions:</p>
<p>$$\mathrm{KL}(\rho\,\|\,\hat\rho_j)=\rho\ln\frac{\rho}{\hat\rho_j}
+(1-\rho)\ln\frac{1-\rho}{1-\hat\rho_j}$$</p>
<p>$$L=\underbrace{L_{\text{recon}}}_{\text{MSE or BCE}}
+\;\beta\sum_j \mathrm{KL}(\rho\,\|\,\hat\rho_j)$$</p>
<p>The only thing you need for the backward pass is its derivative:</p>
<p>$$\frac{\partial\,\mathrm{KL}}{\partial\hat\rho_j}
=-\frac{\rho}{\hat\rho_j}+\frac{1-\rho}{1-\hat\rho_j}$$</p>
<p><b>Where it enters:</b> the penalty is a function of the hidden activations, so
it adds a term to the hidden-layer delta and nowhere else:</p>
<p>$$\delta_h=\Big(W^{(2)\top}\delta_{\text{out}}
+\beta\Big[-\tfrac{\rho}{\hat\rho}+\tfrac{1-\rho}{1-\hat\rho}\Big]\Big)\odot\sigma'(z_h)$$</p>
<p>That bracketed addition is the entire difference between a plain autoencoder and
a sparse one. Everything else is identical.</p>
</div>

<svg viewBox="0 0 740 232" role="img" aria-label="Where the sparsity penalty enters the backward pass">
<rect x="0" y="0" width="740" height="232" fill="#0d1626" rx="12"/>
<rect x="30" y="76" width="118" height="54" rx="9" fill="#111c30" stroke="#2e3f5e"/>
<text x="89" y="98" fill="#dce9ff" font-size="12" text-anchor="middle" font-family="system-ui">input x</text>
<text x="89" y="116" fill="#8fa3c8" font-size="10.5" text-anchor="middle" font-family="system-ui">= the target too</text>
<rect x="196" y="76" width="140" height="54" rx="9" fill="#133026" stroke="#62e88a" stroke-width="2"/>
<text x="266" y="98" fill="#c8ffe0" font-size="12" text-anchor="middle" font-family="system-ui">hidden a&#8321; = &#963;(W&#185;x)</text>
<text x="266" y="116" fill="#62e88a" font-size="10.5" text-anchor="middle" font-family="system-ui">&#961;&#770; lives HERE</text>
<rect x="384" y="76" width="130" height="54" rx="9" fill="#111c30" stroke="#2e3f5e"/>
<text x="449" y="98" fill="#dce9ff" font-size="12" text-anchor="middle" font-family="system-ui">output a&#8322; = W&#178;a&#8321;</text>
<text x="449" y="116" fill="#8fa3c8" font-size="10.5" text-anchor="middle" font-family="system-ui">linear</text>
<rect x="562" y="76" width="148" height="54" rx="9" fill="#2a1420" stroke="#ff6b81" stroke-width="1.6"/>
<text x="636" y="98" fill="#ff6b81" font-size="12" text-anchor="middle" font-family="system-ui">loss</text>
<text x="636" y="116" fill="#8fa3c8" font-size="10.5" text-anchor="middle" font-family="system-ui">recon + &#946;&#183;KL</text>
<path d="M150 103 L192 103" stroke="#38f0d8" stroke-width="1.8" marker-end="url(#a5)"/>
<path d="M338 103 L380 103" stroke="#38f0d8" stroke-width="1.8" marker-end="url(#a5)"/>
<path d="M516 103 L558 103" stroke="#38f0d8" stroke-width="1.8" marker-end="url(#a5)"/>
<path d="M600 142 C540 185, 360 185, 290 142" stroke="#ff6b81" stroke-width="2" fill="none" stroke-dasharray="5 4" marker-end="url(#a6)"/>
<text x="440" y="182" fill="#ff6b81" font-size="11" text-anchor="middle" font-family="system-ui">&#946;&#183;[ -&#961;/&#961;&#770; + (1-&#961;)/(1-&#961;&#770;) ]  adds into &#948;&#8341;</text>
<path d="M470 62 C420 28, 330 28, 280 62" stroke="#38f0d8" stroke-width="2" fill="none" stroke-dasharray="5 4" marker-end="url(#a5)"/>
<text x="375" y="26" fill="#38f0d8" font-size="11" text-anchor="middle" font-family="system-ui">ordinary backprop:  W&#178;&#7488;&#948;&#8322;</text>
<text x="30" y="214" fill="#8fa3c8" font-size="11" font-family="system-ui">Both arrows meet at the hidden layer, are summed, and THEN multiplied by &#963;'(z&#8341;). That order matters.</text>
<defs><marker id="a5" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
<path d="M0 0 L8 4 L0 8 z" fill="#38f0d8"/></marker>
<marker id="a6" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
<path d="M0 0 L8 4 L0 8 z" fill="#ff6b81"/></marker></defs>
</svg>

<div class="qhead" id="q1"><span class="num">Q1</span>
 <h2 style="margin:0;border:0;padding:0">No sparsity, linear hidden, weights 0 or 1</h2>
 <span class="marks">3 marks</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 2 makeup, Q1 part A.</p>
<div class="box q"><span class="tag">Question</span>
<p>An autoencoder has 2 inputs, 2 hidden neurons, 2 outputs, linear output
activation and zero biases. If <b>no sparsity constraint</b> is used and the
hidden layer is <b>linear</b>, what are \(W^{(1)}\) and \(W^{(2)}\) after training,
and what is the loss? Assume weights can only be 1 or 0.</p></div>
<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<h4>Reason about it; there is nothing to compute</h4>
<p>With linear activations everywhere and no penalty, the network computes
\(\hat x = W^{(2)}W^{(1)}x\) and the loss is \(\|x-\hat x\|^2\). The hidden layer
is <b>the same width as the input</b> (2 and 2), so nothing forces compression:
the network can afford to copy its input straight through.</p>
<div class="calc">We need   W&#178;W&#185; = I      (then x&#770; = x and the loss is zero)

Restricted to entries in {0, 1}, the obvious solution is

  W&#185; = [1 0]      W&#178; = [1 0]      W&#178;W&#185; = [1 0] = I  &#10003;
       [0 1]           [0 1]              [0 1]

<b>Loss after training = 0</b></div>
<p><b>Say why this is the whole point of the question:</b> an autoencoder whose
hidden layer is as wide as its input (an <i>overcomplete</i>, or here
equally-wide, autoencoder) with no regularisation learns the <b>identity
function</b>. It achieves zero reconstruction error and has learned nothing
useful &mdash; no compression, no structure, just a copy.</p>
<div class="box key"><span class="tag">This is the argument for everything in U5</span>
<p>That failure is precisely why we add constraints. Make the hidden layer narrower
(undercomplete &rarr; PCA, as in U4), or keep it wide and add a penalty that stops
it copying &mdash; a sparsity penalty, which is this chapter. The exam likes this
question because part A sets up part B.</p>
<p>Note the permutation \(W^{(1)}=\begin{bmatrix}0&1\\1&0\end{bmatrix}\) with
\(W^{(2)}\) the same also gives \(W^{(2)}W^{(1)}=I\). Any such pair is correct;
mention that the solution is not unique.</p></div>
</div></details>

<div class="qhead" id="q2"><span class="num">Q2</span>
 <h2 style="margin:0;border:0;padding:0">One iteration with the sparsity constraint</h2>
 <span class="marks">5 marks</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 2 makeup, Q1 part B.</p>
<div class="box q"><span class="tag">Question</span>
<p>Same autoencoder, now with <b>sigmoid</b> hidden activation, linear output,
sparsity target \(\rho=0.2\), learning rate \(\eta=0.15\), zero biases, and</p>
<p>$$x=\begin{bmatrix}1\\0\end{bmatrix},\quad
W^{(1)}=\begin{bmatrix}0.5&-0.4\\0.3&0.2\end{bmatrix},\quad
W^{(2)}=\begin{bmatrix}0.6&0.1\\-0.2&0.3\end{bmatrix}$$</p>
<p>Calculate \(W^{(1)}\) after one iteration.</p></div>
<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<h4>Forward pass</h4>
<div class="calc">z&#185; = W&#185;x = [0.5  -0.4][1]   = [0.5]
            [0.3   0.2][0]     [0.3]

a&#185; = &#963;(z&#185;) = [ &#963;(0.5) ] = [<b>0.62246</b>]
              [ &#963;(0.3) ]   [<b>0.57444</b>]

z&#178; = W&#178;a&#185; = [ 0.6  0.1][0.62246]
             [-0.2  0.3][0.57444]

  z&#178;&#8321; = 0.6(0.62246) + 0.1(0.57444) = 0.373476 + 0.057444 = <b>0.43092</b>
  z&#178;&#8322; = -0.2(0.62246) + 0.3(0.57444) = -0.124492 + 0.172333 = <b>0.04784</b>

a&#178; = z&#178;  (linear output)</div>
<div class="box trap"><span class="tag">The official solution sheet has an arithmetic slip here</span>
<p>The handwritten sheet gets \(a^{(1)}\) right at \((0.622,\,0.574)\) but then
writes \(z^{(2)}=(0.418,\,0.0707)\). Re-doing that product from its own numbers
gives \((0.4309,\,0.0478)\), as above. Every later figure on the sheet inherits the
slip, so <b>do not reconcile your answer to it</b> &mdash; recompute from the
matrices.</p></div>
<h4>Output error</h4>
<div class="calc">target y = x = [1, 0]      <span class="c">(autoencoder)</span>

&#948;&#178; = a&#178; - y = [0.43092 - 1] = [<b>-0.56908</b>]
             [0.04784 - 0]   [<b> 0.04784</b>]

<span class="c">(linear output + squared error gives delta = a - y directly)</span></div>
<h4>Backpropagate, and add the sparsity term</h4>
<div class="calc">ordinary part:   W&#178;&#7488;&#948;&#178;

  W&#178;&#7488; = [ 0.6  -0.2]
        [ 0.1   0.3]

  (W&#178;&#7488;&#948;&#178;)&#8321; = 0.6(-0.56908) + (-0.2)(0.04784) = -0.341448 - 0.009568 = <b>-0.351016</b>
  (W&#178;&#7488;&#948;&#178;)&#8322; = 0.1(-0.56908) + ( 0.3)(0.04784) = -0.056908 + 0.014352 = <b>-0.042556</b>

sparsity part:   &#961; = 0.2,  &#961;&#770; = a&#185; (single sample)

  dKL/d&#961;&#770;&#8321; = -0.2/0.62246 + 0.8/(1-0.62246) = -0.32130 + 2.11897 = <b>1.79767</b>
  dKL/d&#961;&#770;&#8322; = -0.2/0.57444 + 0.8/(1-0.57444) = -0.34816 + 1.87988 = <b>1.53172</b>

&#963;'(z&#185;) = a&#185;(1 - a&#185;)

  &#963;'&#8321; = 0.62246(1 - 0.62246) = 0.62246 &#215; 0.37754 = <b>0.23500</b>
  &#963;'&#8322; = 0.57444(1 - 0.57444) = 0.57444 &#215; 0.42556 = <b>0.24446</b>

&#948;&#185; = ( W&#178;&#7488;&#948;&#178; + &#946;&#183;dKL/d&#961;&#770; ) &#8857; &#963;'(z&#185;)       with &#946; = 1

  &#948;&#185;&#8321; = (-0.351016 + 1.79767)(0.23500) = (1.446654)(0.23500) = <b>0.33997</b>
  &#948;&#185;&#8322; = (-0.042556 + 1.53172)(0.24446) = (1.489164)(0.24446) = <b>0.36404</b></div>
<h4>The weight update</h4>
<div class="calc">&#8706;L/&#8706;W&#185; = &#948;&#185; x&#7488;,  and x = [1, 0]&#7488;, so only the FIRST COLUMN gets a gradient:

&#8706;L/&#8706;W&#185; = [0.33997] [1  0] = [0.33997   0]
          [0.36404]           [0.36404   0]

W&#185; &#8592; W&#185; - 0.15 &#183; &#8706;L/&#8706;W&#185;

  w&#8321;&#8321; = 0.5  - 0.15(0.33997) = 0.5  - 0.050996 = <b>0.44900</b>
  w&#8322;&#8321; = 0.3  - 0.15(0.36404) = 0.3  - 0.054606 = <b>0.24539</b>
  w&#8321;&#8322; = -0.4 - 0.15(0) = <b>-0.40000</b>   (unchanged)
  w&#8322;&#8322; =  0.2 - 0.15(0) = <b> 0.20000</b>   (unchanged)

<b>W&#185; = [ 0.44900  -0.40000 ]</b>
<b>     [ 0.24539   0.20000 ]</b></div>
<div class="box key"><span class="tag">Read the signs &mdash; the sparsity term is in charge</span>
<p>The reconstruction gradient alone would be \((-0.0825,-0.0104)\) and would push
the weights <b>up</b>. With the KL term the delta flips sign to
\((+0.340,+0.364)\) and the weights come <b>down</b> instead.</p>
<p>That is the penalty doing its job: both hidden units are firing at about 0.6
when the target is 0.2, so the dominant instruction is <i>turn yourselves down</i>,
and it outweighs the reconstruction's wish to turn them up. If your answer has the
weights increasing, you have probably dropped the KL term.</p></div>
<div class="box trap"><span class="tag">Four things to state, because the question does not</span>
<ol>
<li><b>\(\beta\) is not given.</b> I used \(\beta=1\). <b>Write that down.</b>
 Any \(\beta\) is markable if declared; an undeclared one is not.</li>
<li><b>\(\hat\rho\) over one sample is just \(a^{(1)}\).</b> Properly it is a batch
 average, but with a single input there is nothing to average. Say so.</li>
<li><b>The second column of \(W^{(1)}\) cannot change</b>, because \(x_2=0\) and the
 gradient is \(\delta^{(1)}x^\top\). Show the zeros rather than omitting them.</li>
<li><b>Linear output &rarr; \(\delta=a-y\) with no \(\sigma'\).</b> Only the hidden
 layer gets \(\sigma'\), because only it has a sigmoid.</li>
</ol></div>
<div class="box pat"><span class="tag">Order of operations &mdash; the one structural mistake</span>
<p>Sum the two contributions <b>first</b>, then multiply by \(\sigma'\):</p>
<p>$$\delta^{(1)}=\big(W^{(2)\top}\delta^{(2)}+\beta\,\mathrm{KL}'\big)\odot\sigma'(z^{(1)})
\;\;\ne\;\;W^{(2)\top}\delta^{(2)}\odot\sigma'+\beta\,\mathrm{KL}'$$</p>
<p>Both terms are gradients with respect to the <i>activation</i> \(a^{(1)}\), so
both must pass through the same \(\sigma'\) to become gradients with respect to
\(z^{(1)}\). Applying it to only one of them is a genuine conceptual error, not a
rounding difference.</p></div>
</div></details>

<h2 id="close">What to carry into the exam</h2>
<div class="box key"><span class="tag">U5 in five lines</span>
<ul>
<li>\(\mathrm{KL}(\rho\|\hat\rho)=\rho\ln\frac{\rho}{\hat\rho}+(1-\rho)\ln\frac{1-\rho}{1-\hat\rho}\)</li>
<li>\(\mathrm{KL}'=-\frac{\rho}{\hat\rho}+\frac{1-\rho}{1-\hat\rho}\) &mdash; this is
 all you need for the backward pass.</li>
<li>It enters <b>only</b> the hidden delta, summed with \(W^{(2)\top}\delta^{(2)}\)
 <i>before</i> \(\sigma'\) is applied.</li>
<li>An unregularised equal-width linear autoencoder learns the identity and zero
 loss &mdash; the motivation for the whole chapter.</li>
<li>Declare \(\beta\). Declare that \(\hat\rho=a^{(1)}\) for one sample.</li>
</ul></div>
'''
