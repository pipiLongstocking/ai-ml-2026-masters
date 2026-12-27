TITLE = "U4 &middot; Autoencoders &mdash; practice"
NAV = [('h','On this page'),
       ('a','Refresher: the two things asked','rec',''),
       ('h','Questions'),
       ('a','Q1 &middot; Linear AE, tied weights','q1','4'),
       ('a','Q2 &middot; Forward pass, loss, one update','q2','4.5'),
       ('a','Q3 &middot; Linear AE with L2','q3','5'),
       ('a','Q4 &middot; Transposed convolution','q4','3'),
       ('h','Last look'),
       ('a','What to carry into the exam','close','')]

BODY = r'''
<h1>U4 &middot; Autoencoders, by hand</h1>
<p class="lede">Autoencoders are the most heavily examined chapter in this folder:
they appear in every single paper, usually twice, and usually for 8&ndash;10 marks.
Two question shapes dominate &mdash; <i>prove the linear autoencoder is PCA</i>, and
<i>push one input through and do one gradient step</i>.</p>

<div class="box pat"><span class="tag">Study this chapter first, then come here</span>
<p>Read the U4 companion, then attempt each question on paper before revealing.</p></div>

<h2 id="rec">Refresher &mdash; the two things they ask</h2>
<div class="box refresh"><span class="tag">1. The linear autoencoder <i>is</i> PCA</span>
<p>An autoencoder with linear activations, one hidden unit, and <b>tied weights</b>
(decoder matrix = encoder matrix transposed) reconstructs
\(\hat x = W^\top W x\). Minimising \(\|x-\hat x\|^2\) over unit-norm \(W\) is
exactly the PCA objective, so the optimum is:</p>
<p>$$W^\star = v_1^\top,\quad\text{the unit eigenvector of }\Sigma\text{ with the largest eigenvalue}$$</p>
<p>No gradient descent is needed. If a question gives you a learning rate and then
asks for the weights &ldquo;after training&rdquo;, the learning rate is a
<b>distractor</b>: training converges to the top eigenvector whatever it was.</p>
</div>
<div class="box refresh"><span class="tag">2. Forward pass, loss, one backward step</span>
<p>Three rules cover every version of this question:</p>
<ul>
<li><b>Match the output activation to the data.</b> Binary / one-hot input &rarr;
 sigmoid output and <b>binary cross-entropy</b> loss. Real-valued input &rarr;
 linear output and <b>mean squared error</b>.</li>
<li><b>Sigmoid output with BCE, or linear output with MSE, both give the same clean
 result:</b> \(\delta_{\text{out}} = o - y\). The derivative of the activation
 cancels against the derivative of the loss. Do not multiply by \(\sigma'\) again
 &mdash; that is the single commonest error in this question.</li>
<li><b>In an autoencoder the target <i>is</i> the input</b>, \(y=x\). Easy to
 forget when the question never writes \(y\) down.</li>
</ul>
<p>$$\delta_h=\Big(\sum_k \delta_{\text{out},k}w_{hk}\Big)\sigma'(z_h),
\qquad \sigma'(z)=\sigma(z)\big(1-\sigma(z)\big),
\qquad w\leftarrow w-\eta\,\delta\,(\text{input to that weight})$$</p>
</div>

<svg viewBox="0 0 740 300" role="img" aria-label="Tied-weight linear autoencoder equals PCA">
<rect x="0" y="0" width="740" height="300" fill="#0d1626" rx="12"/>
<text x="186" y="26" fill="#38f0d8" font-size="13" font-weight="700" text-anchor="middle" font-family="system-ui">tied-weight linear autoencoder</text>
<circle cx="78" cy="96" r="17" fill="#1b2742" stroke="#2e3f5e" stroke-width="1.4"/>
<text x="78" y="101" fill="#dce9ff" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">x&#8321;</text>
<circle cx="78" cy="168" r="17" fill="#1b2742" stroke="#2e3f5e" stroke-width="1.4"/>
<text x="78" y="173" fill="#dce9ff" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">x&#8322;</text>
<circle cx="186" cy="132" r="19" fill="#133026" stroke="#62e88a" stroke-width="2.2"/>
<text x="186" y="137" fill="#c8ffe0" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">h</text>
<circle cx="294" cy="96" r="17" fill="#1b2742" stroke="#2e3f5e" stroke-width="1.4"/>
<text x="294" y="101" fill="#dce9ff" font-size="11" text-anchor="middle" font-family="ui-monospace,monospace">x&#770;&#8321;</text>
<circle cx="294" cy="168" r="17" fill="#1b2742" stroke="#2e3f5e" stroke-width="1.4"/>
<text x="294" y="173" fill="#dce9ff" font-size="11" text-anchor="middle" font-family="ui-monospace,monospace">x&#770;&#8322;</text>
<line x1="95" y1="96" x2="168" y2="126" stroke="#38f0d8" stroke-width="1.8"/>
<line x1="95" y1="168" x2="168" y2="138" stroke="#38f0d8" stroke-width="1.8"/>
<line x1="204" y1="126" x2="277" y2="96" stroke="#ffb454" stroke-width="1.8"/>
<line x1="204" y1="138" x2="277" y2="168" stroke="#ffb454" stroke-width="1.8"/>
<text x="124" y="104" fill="#38f0d8" font-size="11.5" font-family="ui-monospace,monospace">W</text>
<text x="243" y="104" fill="#ffb454" font-size="11.5" font-family="ui-monospace,monospace">W&#7488;</text>
<text x="186" y="196" fill="#8fa3c8" font-size="11" text-anchor="middle" font-family="system-ui">h = Wx,  x&#770; = W&#7488;h = W&#7488;Wx</text>
<text x="186" y="213" fill="#8fa3c8" font-size="11" text-anchor="middle" font-family="system-ui">linear activations throughout</text>
<line x1="372" y1="22" x2="372" y2="250" stroke="#22304d" stroke-width="1.4" stroke-dasharray="5 5"/>
<text x="556" y="26" fill="#ffb454" font-size="13" font-weight="700" text-anchor="middle" font-family="system-ui">what the optimum looks like</text>
<line x1="430" y1="200" x2="682" y2="200" stroke="#2e3f5e" stroke-width="1.2"/>
<line x1="446" y1="60" x2="446" y2="216" stroke="#2e3f5e" stroke-width="1.2"/>
<circle cx="500" cy="160" r="4.5" fill="#6aa6ff"/><circle cx="545" cy="120" r="4.5" fill="#6aa6ff"/>
<circle cx="590" cy="145" r="4.5" fill="#6aa6ff"/><circle cx="635" cy="100" r="4.5" fill="#6aa6ff"/>
<circle cx="520" cy="175" r="4.5" fill="#6aa6ff"/><circle cx="615" cy="85" r="4.5" fill="#6aa6ff"/>
<line x1="478" y1="183" x2="658" y2="76" stroke="#62e88a" stroke-width="2.6"/>
<text x="650" y="68" fill="#62e88a" font-size="11.5" font-family="system-ui">W = v&#8321;</text>
<line x1="556" y1="86" x2="590" y2="145" stroke="#ff6b81" stroke-width="1.6" stroke-dasharray="4 3"/>
<text x="600" y="172" fill="#ff6b81" font-size="10.5" font-family="system-ui">what is lost</text>
<text x="446" y="238" fill="#8fa3c8" font-size="11" font-family="system-ui">the hidden unit stores the position ALONG the green line;</text>
<text x="446" y="254" fill="#8fa3c8" font-size="11" font-family="system-ui">the perpendicular part (red) is the reconstruction error = &#955;&#8322;</text>
<rect x="36" y="252" width="312" height="34" rx="8" fill="#0a1322" stroke="#22304d"/>
<text x="52" y="274" fill="#38f0d8" font-size="11.5" font-family="system-ui">So &quot;train the autoencoder&quot; = &quot;find the top eigenvector&quot;.</text>
</svg>

<div class="qhead" id="q1"><span class="num">Q1</span>
 <h2 style="margin:0;border:0;padding:0">Linear autoencoder with tied weights</h2>
 <span class="marks">4 marks</span></div>
<p class="src">EC-2 2025&ndash;26 SET 1 Q3 and SET 2 Q3. Both sets are below &mdash;
and there is a surprise in the comparison.</p>

<div class="box q"><span class="tag">Question</span>
<p>Consider a linear autoencoder with 2 inputs, 1 hidden neuron, linear
activations, and tied weights (the input&ndash;hidden weight matrix is the
transpose of the hidden&ndash;output weight matrix).</p>
<p><b>SET 1:</b> training data \(\{[2,0],[0,2],[3,1],[1,3]\}\), learning rate 0.1.<br>
<b>SET 2:</b> training data \(\{[3,1],[1,3],[4,2],[2,4]\}\), learning rate 0.05.</p>
<p>Mean-centre the data and normalise it for unit covariance. Derive the optimal
encoder weights after training. Assume the initial weights are random in \((0,1)\).</p>
</div>

<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<h4>Step 1 &mdash; centre both datasets, and notice something</h4>
<div class="calc"><b>SET 1</b>   data [2,0] [0,2] [3,1] [1,3]
   mean = ((2+0+3+1)/4, (0+2+1+3)/4) = (6/4, 6/4) = <b>(1.5, 1.5)</b>
   centred:  [ 0.5, -1.5]  [-1.5,  0.5]  [ 1.5, -0.5]  [-0.5,  1.5]

<b>SET 2</b>   data [3,1] [1,3] [4,2] [2,4]
   mean = ((3+1+4+2)/4, (1+3+2+4)/4) = (10/4, 10/4) = <b>(2.5, 2.5)</b>
   centred:  [ 0.5, -1.5]  [-1.5,  0.5]  [ 1.5, -0.5]  [-0.5,  1.5]

<b>The two centred datasets are IDENTICAL.</b>  Set 2 is Set 1 shifted by (1,1),
and centring removes the shift. Both sets have the same answer.</div>
<h4>Step 2 &mdash; the covariance matrix</h4>
<div class="calc">&#931; = (1/N) X&#7580;&#7488; X&#7580;

&#931;&#8321;&#8321; = (0.5&#178; + 1.5&#178; + 1.5&#178; + 0.5&#178;)/4 = (0.25+2.25+2.25+0.25)/4 = 5/4 = <b>1.25</b>
&#931;&#8322;&#8322; = (1.5&#178; + 0.5&#178; + 0.5&#178; + 1.5&#178;)/4 = 5/4 = <b>1.25</b>
&#931;&#8321;&#8322; = (0.5)(-1.5) + (-1.5)(0.5) + (1.5)(-0.5) + (-0.5)(1.5)  all over 4
     = (-0.75 - 0.75 - 0.75 - 0.75)/4 = -3/4 = <b>-0.75</b>

&#931; = [ 1.25  -0.75 ]
    [ -0.75  1.25 ]</div>
<h4>Step 3 &mdash; eigen-decomposition (use the 2&times;2 shortcut)</h4>
<p>For \(\begin{bmatrix}a&b\\b&a\end{bmatrix}\) the eigenvalues are always
\(a+b\) and \(a-b\), with eigenvectors \([1,1]\) and \([1,-1]\). No determinant
expansion needed.</p>
<div class="calc">&#955;&#8321; = a - b = 1.25 - (-0.75) = <b>2.00</b>   with eigenvector [1, -1]
&#955;&#8322; = a + b = 1.25 + (-0.75) = <b>0.50</b>   with eigenvector [1,  1]

<span class="c">check: &#955;&#8321; + &#955;&#8322; = 2.5 = trace = 1.25 + 1.25  &#10003;</span>

Normalise the top one:  |[1,-1]| = &#8730;2

<b>W = [1/&#8730;2, -1/&#8730;2] = [0.7071, -0.7071]</b>   (or its negative)</div>
<p>Sanity check in words: the covariance is <b>negative</b>, so the two features
move in opposite directions &mdash; look at the centred data, every row has one
positive and one negative entry. The dominant direction must therefore have
opposite signs, which \([1,-1]\) does and \([1,1]\) does not.</p>
<h4>Step 4 &mdash; answer the question that was asked</h4>
<div class="box key"><span class="tag">The learning rate is a distractor</span>
<p>The question gives \(\eta=0.1\) (Set 1) and \(\eta=0.05\) (Set 2) and asks for
the weights <b>after training</b>, not after one step. Gradient descent on this
objective converges to the top eigenvector regardless of \(\eta\) and regardless of
the random initialisation; \(\eta\) affects only how long it takes. Say that
explicitly &mdash; it shows you know why the answer is an eigenvector rather than
the result of an arithmetic recursion.</p>
<p>The optimal reconstruction error is the eigenvalue you threw away:
\(\lambda_2=0.5\) per sample.</p></div>
<div class="box trap"><span class="tag">&ldquo;Normalise for unit covariance&rdquo; &mdash; an ambiguity, and how to handle it</span>
<p>Read literally, whitening the data to unit covariance makes \(\Sigma=I\): every
direction then has variance 1, every unit vector is an eigenvector, and the
question has <b>no unique answer</b>. That cannot be the intent.</p>
<p>The workable reading is: centre, compute the covariance, take the top
eigenvector, and report \(W\) <b>normalised to unit length</b> &mdash; which is
what &ldquo;unit&rdquo; is doing in the sentence. <b>State the assumption at the
top of your answer</b>; the paper's own instructions tell you to state assumptions,
and this is precisely such a case.</p></div>
<div class="box trap"><span class="tag">Divide by \(N\) or \(N-1\)?</span>
<p>With \(N\): \(\Sigma=\begin{bmatrix}1.25&-0.75\\-0.75&1.25\end{bmatrix}\),
\(\lambda=2.0,\,0.5\). With \(N-1\):
\(\begin{bmatrix}1.667&-1\\-1&1.667\end{bmatrix}\), \(\lambda=2.667,\,0.667\).
<b>The eigenvectors are identical either way</b> &mdash; scaling a matrix scales
its eigenvalues, not its eigenvectors. So \(W\) is unaffected and you cannot lose
the main mark here. State which you used and move on.</p></div>
</div></details>

<div class="qhead" id="q2"><span class="num">Q2</span>
 <h2 style="margin:0;border:0;padding:0">Forward pass, loss, and one weight update</h2>
 <span class="marks">1.5+1+1+4.5 = 8 marks</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 2 regular Q1, and SEM 1 Q1B &mdash; the same
question two years running.</p>

<div class="box q"><span class="tag">Question</span>
<p>A fully connected autoencoder has two-dimensional one-hot input and one hidden
layer with sigmoid activation. At iteration \(t\) the weights are
\(w_1=0,\;w_2=1\) (input&nbsp;&rarr;&nbsp;hidden) and \(w_3=1,\;w_4=0\)
(hidden&nbsp;&rarr;&nbsp;output). The input is \(x_1=1,\;x_2=0\). All biases are
zero, learning rate 0.25, momentum constant 0.75; at \(t-1\),
\(w_1=-0.5,w_2=0.5,w_3=0.5,w_4=-0.5\).</p>
<p><b>(a)</b> What activation function will you choose at the output node?<br>
<b>(b)</b> What loss function will you choose?<br>
<b>(c)</b> What is the value of the loss at iteration \(t\)?<br>
<b>(d)</b> What are \(w_1\) and \(w_3\) at iteration \(t+1\), using ordinary
gradient descent?</p>
</div>

<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<h4>(a) and (b) &mdash; decide these from the data, not from habit</h4>
<p><b>Output activation: sigmoid.</b> The input is one-hot, so every target is 0 or
1; a sigmoid output is bounded in \((0,1)\) and can represent a per-node
probability. A linear output could return 1.7 or \(-0.3\), which is meaningless
for a binary target.</p>
<p><b>Loss: binary cross-entropy, summed over the output nodes.</b></p>
<p>$$L=-\sum_k\Big[y_k\ln o_k+(1-y_k)\ln(1-o_k)\Big]$$</p>
<p>BCE is the negative log-likelihood of a Bernoulli output, which is the right
model for binary data. (Had the input been real-valued, the answers would be
<i>linear</i> and <i>MSE</i> &mdash; that is the variant in the makeup paper.)</p>
<h4>(c) The forward pass</h4>
<div class="calc">hidden pre-activation:
  z_h = w&#8321;x&#8321; + w&#8322;x&#8322; = (0)(1) + (1)(0) = <b>0</b>
  h   = &#963;(0) = 1/(1 + e&#8304;) = <b>0.5</b>

output pre-activations:
  z&#8321; = w&#8323;h = (1)(0.5) = 0.5
  z&#8322; = w&#8324;h = (0)(0.5) = 0

outputs:
  o&#8321; = &#963;(0.5) = 1/(1 + e&#8315;&#8304;&#8231;&#8309;) = <b>0.6225</b>
  o&#8322; = &#963;(0)   = <b>0.5000</b>

target y = x = [1, 0]   <span class="c">(autoencoder: the target IS the input)</span>

L = -[ 1&#183;ln(0.6225) + 0 ] - [ 0 + 1&#183;ln(1 - 0.5) ]
  = -ln(0.6225) - ln(0.5)
  = 0.4741 + 0.6931
  = <b>1.1672</b></div>
<p>The official sheet rounds \(o_1\) to 0.62 and reports <b>1.165</b>. Both are
right; quote more decimals and you will match 1.167.</p>
<h4>(d) One gradient-descent step</h4>
<div class="calc">For sigmoid output + BCE, the output error is simply o - y:

  &#948;&#8321; = o&#8321; - y&#8321; = 0.6225 - 1 = <b>-0.3775</b>
  &#948;&#8322; = o&#8322; - y&#8322; = 0.5000 - 0 = <b>+0.5000</b>

<b>w&#8323;</b> (hidden &#8594; output 1), input to this weight is h:
  &#8706;L/&#8706;w&#8323; = &#948;&#8321; &#183; h = (-0.3775)(0.5) = -0.18877
  w&#8323; &#8592; 1 - 0.25(-0.18877) = 1 + 0.04719 = <b>1.0472</b>

<b>w&#8321;</b> (input 1 &#8594; hidden). Backpropagate through the hidden sigmoid:
  &#948;_h = (&#948;&#8321;w&#8323; + &#948;&#8322;w&#8324;) &#183; &#963;'(z_h)
      = ((-0.3775)(1) + (0.5)(0)) &#183; h(1-h)
      = (-0.3775)(0.5)(0.5)
      = (-0.3775)(0.25) = <b>-0.09438</b>
  &#8706;L/&#8706;w&#8321; = &#948;_h &#183; x&#8321; = (-0.09438)(1) = -0.09438
  w&#8321; &#8592; 0 - 0.25(-0.09438) = <b>+0.02360</b></div>
<p>Both weights move <b>up</b>, which is the right direction: \(o_1=0.62\) is below
its target of 1, so the path feeding output 1 should strengthen.</p>
<div class="box trap"><span class="tag">Four traps in this one question</span>
<ol>
<li><b>The momentum constant is given and must not be used.</b> Part (d) says
 &ldquo;<i>ordinary</i> gradient descent&rdquo;. The 0.75 and the \(t-1\) weights
 are there for a different sub-part (or purely as a distractor). Using them is a
 wrong answer to the question asked.</li>
<li><b>Do not multiply \(\delta_{\text{out}}\) by \(\sigma'\).</b> With BCE the
 \(\sigma'\) cancels; \(\delta=o-y\) already. Multiplying again gives
 \(-0.0886\) and the wrong update.</li>
<li><b>\(\sigma'\) <i>is</i> needed at the hidden layer</b>, where the loss does not
 cancel it. Here \(h(1-h)=0.25\), the maximum value a sigmoid derivative can take.</li>
<li><b>\(w_4\)'s path contributes nothing</b> because \(w_4=0\). Write the term and
 show it vanishing rather than omitting it.</li>
</ol></div>
<div class="box key"><span class="tag">Why \(h=0.5\) exactly</span>
<p>The input is one-hot with \(x_2=0\), and \(w_1=0\), so <i>both</i> terms of
\(z_h\) vanish and \(\sigma(0)=0.5\). The hidden unit carries no information about
which input was presented &mdash; a dead unit at this iteration. The gradient step
is what starts to fix it: \(w_1\) moves off zero.</p></div>
</div></details>

<div class="qhead" id="q3"><span class="num">Q3</span>
 <h2 style="margin:0;border:0;padding:0">Linear autoencoder with L2 regularisation</h2>
 <span class="marks">5 marks</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 1, Q3. A calculus question dressed as a network.</p>
<div class="box q"><span class="tag">Question</span>
<p>A single-hidden-layer autoencoder has 1-D input \(X\), 1-D hidden state \(Z\)
and 1-D output \(Y\). The weight from \(X\) to \(Z\) is \(\alpha\), and from \(Z\)
to \(Y\) is \(\beta\). All neurons use identity activations and zero bias.
\(X\sim\text{Uniform}(-2,2)\). What values of \(\alpha,\beta\) minimise the
expected squared-error loss together with the L2 penalty
\(\lambda(\alpha^2+\beta^2)\), with \(\lambda=0.5\)?</p></div>
<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<h4>Step 1 &mdash; write the loss as a function of two numbers</h4>
<div class="calc">forward:  Z = &#945;X,   Y = &#946;Z = &#945;&#946;X
error:    X - Y = X(1 - &#945;&#946;)

J(&#945;,&#946;) = E[(X - &#945;&#946;X)&#178;] + &#955;(&#945;&#178; + &#946;&#178;)
       = E[X&#178;](1 - &#945;&#946;)&#178; + 0.5(&#945;&#178; + &#946;&#178;)</div>
<h4>Step 2 &mdash; the one piece of probability you need</h4>
<div class="calc">For X ~ Uniform(a, b):   Var(X) = (b-a)&#178;/12,   E[X] = (a+b)/2

Here a=-2, b=2:   E[X] = 0,   Var(X) = 16/12 = 4/3

E[X&#178;] = Var(X) + (E[X])&#178; = 4/3 + 0 = <b>4/3</b></div>
<h4>Step 3 &mdash; minimise</h4>
<p>The loss depends on \(\alpha,\beta\) only through the product \(\alpha\beta\) in
the first term, and symmetrically in the second. So the optimum has
\(|\alpha|=|\beta|\); write \(\alpha=\beta=c\).</p>
<div class="calc">J(c) = (4/3)(1 - c&#178;)&#178; + 0.5(2c&#178;) = (4/3)(1 - c&#178;)&#178; + c&#178;

dJ/dc = (4/3)&#183;2(1 - c&#178;)(-2c) + 2c
      = -(16/3)c(1 - c&#178;) + 2c
      = 2c [ 1 - (8/3)(1 - c&#178;) ]

Setting to zero:  c = 0,  or  1 = (8/3)(1 - c&#178;)

   1 - c&#178; = 3/8
   c&#178;     = 1 - 3/8 = 5/8
   c      = &#177;&#8730;(5/8) = <b>&#177;0.7906</b>

J(0) = 4/3 = 1.3333     J(0.7906) = <b>0.8125</b>   &#8594; the non-zero solution wins</div>
<p><b>Answer:</b> \(\alpha=\beta=\pm0.7906\) (both the same sign, since their
product must be positive). This matches the official solution's
\((1-3/8)^{0.5}\).</p>
<div class="box key"><span class="tag">What the number is telling you</span>
<p>Without regularisation the optimum is \(\alpha\beta=1\) &mdash; perfect
reconstruction. The penalty pulls the product down to \(\alpha\beta=5/8=0.625\):
the autoencoder deliberately <b>under-reconstructs</b> to keep its weights small.
The general result is worth remembering:</p>
<p>$$\alpha\beta=1-\frac{\lambda}{E[X^2]}$$</p>
<p>so if \(\lambda\ge E[X^2]\) the optimum collapses to \(\alpha=\beta=0\) &mdash;
the network switches off entirely. Here \(\lambda/E[X^2]=0.5/(4/3)=3/8\), safely
below 1.</p></div>
<div class="box trap"><span class="tag">Two things to check</span>
<ul>
<li><b>\(E[X^2]\ne(E[X])^2\).</b> \(E[X]=0\) here, but \(E[X^2]=4/3\). Using 0
 collapses the whole problem.</li>
<li><b>Check the second-order condition</b>, or at least evaluate \(J\) at both
 stationary points as above. \(c=0\) <i>is</i> a stationary point and it is the
 wrong one.</li>
</ul></div>
</div></details>

<div class="qhead" id="q4"><span class="num">Q4</span>
 <h2 style="margin:0;border:0;padding:0">Transposed convolution</h2>
 <span class="marks">1+2 = 3 marks</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 1, Q1A. Relevant because the decoder of a
convolutional autoencoder is built from these.</p>
<div class="box q"><span class="tag">Question</span>
<p>A \(2\times2\) image \(I=\begin{bmatrix}25&60\\10&30\end{bmatrix}\) and a
\(3\times3\) kernel \(F=\begin{bmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{bmatrix}\).
What is the size of the feature map obtained by transposed convolution with valid
padding and stride 2, and what are its values?</p></div>
<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<h4>The size</h4>
<div class="calc">For transposed convolution:   H_out = (H_in - 1)&#183;stride + kernel

H_out = (2 - 1)&#183;2 + 3 = 2 + 3 = <b>5</b>

Feature map is <b>5&#215;5</b>.</div>
<p>Transposed convolution runs the sizing formula of ordinary convolution
<i>backwards</i> &mdash; it is the operation that would undo the shape change of a
stride-2 convolution, which is exactly why decoders use it.</p>
<h4>The mechanism &mdash; stamp, do not slide</h4>
<div class="box key"><span class="tag">The mental model that makes this easy</span>
<p>Ordinary convolution: slide the kernel over the input, output one number per
position. <b>Transposed convolution is the reverse: each input pixel is a scalar
that multiplies the whole kernel, and the resulting \(3\times3\) stamp is added
into the output at a position set by the stride.</b> Overlaps add up.</p>
<p>With stride 2 and a \(2\times2\) input, the four stamps land at output
positions \((0,0)\), \((0,2)\), \((2,0)\) and \((2,2)\).</p></div>
<div class="calc">Four stamps, each = pixel &#215; F, placed with a stride-2 offset:

25&#183;F at (0,0)        60&#183;F at (0,2)        10&#183;F at (2,0)        30&#183;F at (2,2)
 25  0 -25  0   0      0  0  60  0 -60     0  0   0  0   0      0  0   0  0   0
 25  0 -25  0   0      0  0  60  0 -60     0  0   0  0   0      0  0   0  0   0
 25  0 -25  0   0   +  0  0  60  0 -60  +  10 0 -10  0   0   +  0  0  30  0 -30
  0  0   0  0   0      0  0   0  0   0     10 0 -10  0   0      0  0  30  0 -30
  0  0   0  0   0      0  0   0  0   0     10 0 -10  0   0      0  0  30  0 -30

Sum:
  <b>25   0   35   0  -60</b>
  <b>25   0   35   0  -60</b>
  <b>35   0   55   0  -90</b>
  <b>10   0   20   0  -30</b>
  <b>10   0   20   0  -30</b></div>
<p>Rows 3 is where the top and bottom stamps overlap: \(25+10=35\),
\(-25+60+30-10 = 55\), \(-60-30=-90\). The middle column is zero everywhere
because the kernel's middle column is zero.</p>
<div class="box trap"><span class="tag">The trap</span>
<p>Do not compute this as a normal convolution with padding. The question says
<b>transposed</b>: input pixels scale the kernel, they are not scaled by it. If
your output is \(2\times2\) or smaller than the input, you have done ordinary
convolution.</p></div>
</div></details>

<h2 id="close">What to carry into the exam</h2>
<div class="box key"><span class="tag">U4 in seven lines</span>
<ul>
<li>Linear AE + tied weights + 1 hidden unit = PCA. The answer is the top
 unit eigenvector; the learning rate is a distractor.</li>
<li>For \(\begin{bmatrix}a&b\\b&a\end{bmatrix}\): eigenvalues \(a\pm b\),
 eigenvectors \([1,1]\) and \([1,-1]\). Saves two minutes.</li>
<li>Binary input &rarr; sigmoid + BCE. Real input &rarr; linear + MSE.</li>
<li>\(\delta_{\text{out}}=o-y\). Do not re-apply \(\sigma'\).</li>
<li>\(\sigma'(z)=\sigma(z)(1-\sigma(z))\), needed at hidden layers only.</li>
<li>In an autoencoder, \(y=x\).</li>
<li>Transposed convolution: \(H_{\text{out}}=(H_{\text{in}}-1)s+k\), and each input
 pixel <i>stamps</i> a scaled copy of the kernel.</li>
</ul></div>
'''
