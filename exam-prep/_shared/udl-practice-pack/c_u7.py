TITLE = "U7 &middot; Masking autoregressive models &mdash; practice"
NAV = [('h','On this page'),
       ('a','Refresher: the one idea','rec',''),
       ('h','Questions'),
       ('a','Q1 &middot; WaveNet dilated convolution','q1','6'),
       ('a','Q2 &middot; Sampling from MADE','q2','2'),
       ('a','Q3 &middot; PixelCNN family, Parallel WaveNet','q3','6'),
       ('h','Last look'),
       ('a','What to carry into the exam','close','')]

BODY = r'''
<h1>U7 &middot; Masked and autoregressive models</h1>
<p class="lede">Two kinds of question: a WaveNet arithmetic drill that is free
marks if you keep the indexing straight, and a cluster of recall questions on
MADE, PixelCNN and their variants. Between them they carry about 10 marks in every
paper.</p>

<div class="box pat"><span class="tag">Study this chapter first, then come here</span>
<p>Read the U7 companion, then attempt each question before revealing.</p></div>

<h2 id="rec">Refresher &mdash; the one idea behind all of it</h2>
<div class="box refresh"><span class="tag">Autoregressive = factorise, then enforce with masks</span>
<p>Every model in this chapter computes the same thing:</p>
<p>$$p(x)=\prod_{i=1}^{n}p(x_i\mid x_{&lt;i})$$</p>
<p>The chain rule is exact and free. The engineering problem is making a
<i>neural network</i> respect it &mdash; output \(i\) must not peek at inputs
\(\ge i\). Each model solves that differently:</p>
<table>
<tr><th>Model</th><th>Data</th><th>How the ordering is enforced</th></tr>
<tr><td><b>MADE</b></td><td>vectors</td><td>binary masks on the weight matrices of a plain autoencoder</td></tr>
<tr><td><b>WaveNet</b></td><td>1-D audio</td><td><i>causal</i> convolution &mdash; the filter only reaches backwards &mdash; plus <i>dilation</i> for reach</td></tr>
<tr><td><b>PixelCNN</b></td><td>2-D images</td><td>masked spatial convolution: raster order, mask out the current pixel and everything after it</td></tr>
</table>
<p><b>The shared trade-off:</b> training is parallel (all conditionals at once,
teacher forcing on real data), but <b>sampling is sequential</b> &mdash; \(n\)
forward passes for \(n\) values. That asymmetry is the subject of half the recall
questions in this chapter.</p>
</div>

<div class="qhead" id="q1"><span class="num">Q1</span>
 <h2 style="margin:0;border:0;padding:0">WaveNet causal dilated convolution</h2>
 <span class="marks">3+1+2 = 6 marks</span></div>
<p class="src">EC-2 2025&ndash;26 SET 1 Q4 and SET 2 Q4. Both sets below.</p>

<div class="box q"><span class="tag">Question</span>
<p>A simplified WaveNet predicts the next sample of a 1-D sensor signal. One causal
convolution layer, filter size \(k=2\), dilation \(d=2\), no bias, linear
activation. Unavailable past samples are zero. The convolution is</p>
<p>$$y(t)=w_0\,x(t)+w_1\,x(t-d)$$</p>
<p><b>SET 1:</b> \(x=[1,2,3,4,5]\), \(w=[0.5,\;1.0]\), and \(x(6)=6\).<br>
<b>SET 2:</b> \(x=[2,4,6,8,10]\), \(w=[0.75,\;0.5]\), and \(x(6)=12\).</p>
<p><b>(i)</b> Compute \(y=[y(1),\dots,y(5)]\). <b>(ii)</b> Compute \(y(6)\).
<b>(iii)</b> With \(d=1\) and the same weights, compute \(y(5)\) and compare.</p>
</div>

<svg viewBox="0 0 740 300" role="img" aria-label="Dilated causal convolution, d=2 versus d=1">
<rect x="0" y="0" width="740" height="300" fill="#0d1626" rx="12"/>
<text x="40" y="28" fill="#38f0d8" font-size="13" font-weight="700" font-family="system-ui">d = 2   y(t) = 0.5&#183;x(t) + 1.0&#183;x(t-2)</text>
<circle cx="96" cy="76" r="17" fill="#1b2742" stroke="#2e3f5e" stroke-width="1.3"/>
<text x="96" y="81" fill="#dce9ff" font-size="12.5" text-anchor="middle" font-family="ui-monospace,monospace">1</text>
<text x="96" y="50" fill="#8fa3c8" font-size="10.5" text-anchor="middle" font-family="system-ui">x(1)</text>
<circle cx="204" cy="76" r="17" fill="#1b2742" stroke="#2e3f5e" stroke-width="1.3"/>
<text x="204" y="81" fill="#dce9ff" font-size="12.5" text-anchor="middle" font-family="ui-monospace,monospace">2</text>
<text x="204" y="50" fill="#8fa3c8" font-size="10.5" text-anchor="middle" font-family="system-ui">x(2)</text>
<circle cx="312" cy="76" r="17" fill="#1b2742" stroke="#2e3f5e" stroke-width="1.3"/>
<text x="312" y="81" fill="#dce9ff" font-size="12.5" text-anchor="middle" font-family="ui-monospace,monospace">3</text>
<text x="312" y="50" fill="#8fa3c8" font-size="10.5" text-anchor="middle" font-family="system-ui">x(3)</text>
<circle cx="420" cy="76" r="17" fill="#1b2742" stroke="#2e3f5e" stroke-width="1.3"/>
<text x="420" y="81" fill="#dce9ff" font-size="12.5" text-anchor="middle" font-family="ui-monospace,monospace">4</text>
<text x="420" y="50" fill="#8fa3c8" font-size="10.5" text-anchor="middle" font-family="system-ui">x(4)</text>
<circle cx="528" cy="76" r="17" fill="#1b2742" stroke="#2e3f5e" stroke-width="1.3"/>
<text x="528" y="81" fill="#dce9ff" font-size="12.5" text-anchor="middle" font-family="ui-monospace,monospace">5</text>
<text x="528" y="50" fill="#8fa3c8" font-size="10.5" text-anchor="middle" font-family="system-ui">x(5)</text>
<circle cx="96" cy="150" r="17" fill="#111c30" stroke="#2e3f5e" stroke-width="1.3"/>
<text x="96" y="155" fill="#9fb4d6" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">0.5</text>
<line x1="96" y1="93" x2="96" y2="133" stroke="#2a3a58" stroke-width="1.1"/>
<circle cx="204" cy="150" r="17" fill="#111c30" stroke="#2e3f5e" stroke-width="1.3"/>
<text x="204" y="155" fill="#9fb4d6" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">1.0</text>
<line x1="204" y1="93" x2="204" y2="133" stroke="#2a3a58" stroke-width="1.1"/>
<circle cx="312" cy="150" r="17" fill="#111c30" stroke="#2e3f5e" stroke-width="1.3"/>
<text x="312" y="155" fill="#9fb4d6" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">2.5</text>
<line x1="312" y1="93" x2="312" y2="133" stroke="#2a3a58" stroke-width="1.1"/>
<path d="M96 93 Q204.0 134 308 134" stroke="#2a3a58" stroke-width="1.1" fill="none"/>
<circle cx="420" cy="150" r="17" fill="#111c30" stroke="#2e3f5e" stroke-width="1.3"/>
<text x="420" y="155" fill="#9fb4d6" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">4.0</text>
<line x1="420" y1="93" x2="420" y2="133" stroke="#2a3a58" stroke-width="1.1"/>
<path d="M204 93 Q312.0 134 416 134" stroke="#2a3a58" stroke-width="1.1" fill="none"/>
<circle cx="528" cy="150" r="17" fill="#133026" stroke="#62e88a" stroke-width="2.2"/>
<text x="528" y="155" fill="#c8ffe0" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">5.5</text>
<line x1="528" y1="93" x2="528" y2="133" stroke="#62e88a" stroke-width="2"/>
<path d="M312 93 Q420.0 134 524 134" stroke="#62e88a" stroke-width="2" fill="none"/>
<text x="560" y="155" fill="#62e88a" font-size="11.5" font-family="system-ui">= 0.5(5) + 1.0(3) = 5.5</text>
<text x="40" y="206" fill="#ffb454" font-size="13" font-weight="700" font-family="system-ui">d = 1   same weights, neighbour instead</text>
<circle cx="96" cy="252" r="17" fill="#111c30" stroke="#2e3f5e" stroke-width="1.3"/>
<text x="96" y="257" fill="#9fb4d6" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">0.5</text>
<circle cx="204" cy="252" r="17" fill="#111c30" stroke="#2e3f5e" stroke-width="1.3"/>
<text x="204" y="257" fill="#9fb4d6" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">2.0</text>
<circle cx="312" cy="252" r="17" fill="#111c30" stroke="#2e3f5e" stroke-width="1.3"/>
<text x="312" y="257" fill="#9fb4d6" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">3.5</text>
<circle cx="420" cy="252" r="17" fill="#111c30" stroke="#2e3f5e" stroke-width="1.3"/>
<text x="420" y="257" fill="#9fb4d6" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">5.0</text>
<circle cx="528" cy="252" r="17" fill="#2e2413" stroke="#ffb454" stroke-width="2.2"/>
<text x="528" y="257" fill="#ffd79a" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">6.5</text>
<path d="M433 89 C466 142 478 204 514 239" stroke="#ffb454" stroke-width="2" fill="none" stroke-dasharray="5 4"/>
<path d="M541 89 C584 130 584 198 541 239" stroke="#ffb454" stroke-width="2" fill="none" stroke-dasharray="5 4"/>
<text x="560" y="257" fill="#ffb454" font-size="11.5" font-family="system-ui">= 0.5(5) + 1.0(4) = 6.5</text>
<text x="40" y="288" fill="#8fa3c8" font-size="11" font-family="system-ui">Same two weights, same cost. d=2 reaches back twice as far — that is the only thing dilation buys, and it is enough.</text>
</svg>

<details class="ans"><summary>Reveal the worked answer &mdash; SET 1</summary><div class="ansbody">
<h4>(i) The output sequence</h4>
<p>Write the index arithmetic before any multiplication. With \(d=2\), \(y(t)\)
needs \(x(t)\) and \(x(t-2)\); for \(t=1,2\) that index is \(\le0\), so it is zero.</p>
<div class="calc">y(1) = 0.5&#183;x(1) + 1.0&#183;x(-1) = 0.5(1) + 1.0(<span class="z">0</span>) = <b>0.5</b>
y(2) = 0.5&#183;x(2) + 1.0&#183;x(0)  = 0.5(2) + 1.0(<span class="z">0</span>) = <b>1.0</b>
y(3) = 0.5&#183;x(3) + 1.0&#183;x(1)  = 0.5(3) + 1.0(1) = 1.5 + 1 = <b>2.5</b>
y(4) = 0.5&#183;x(4) + 1.0&#183;x(2)  = 0.5(4) + 1.0(2) = 2.0 + 2 = <b>4.0</b>
y(5) = 0.5&#183;x(5) + 1.0&#183;x(3)  = 0.5(5) + 1.0(3) = 2.5 + 3 = <b>5.5</b>

<b>y = [0.5, 1.0, 2.5, 4.0, 5.5]</b></div>
<h4>(ii) The next step</h4>
<div class="calc">y(6) = 0.5&#183;x(6) + 1.0&#183;x(4) = 0.5(6) + 1.0(4) = 3 + 4 = <b>7.0</b></div>
<p>Note \(y(6)\) needs \(x(4)\), not \(x(5)\) &mdash; the dilation skips a sample.
This is the single most common slip in the question.</p>
<h4>(iii) Changing the dilation to \(d=1\)</h4>
<div class="calc">d = 1:  y(5) = 0.5&#183;x(5) + 1.0&#183;x(4) = 0.5(5) + 1.0(4) = 2.5 + 4 = <b>6.5</b>
d = 2:  y(5) = 0.5&#183;x(5) + 1.0&#183;x(3) = 2.5 + 3                  = <b>5.5</b>

difference = 6.5 - 5.5 = 1.0</div>
<p><b>The comparison the marks are for:</b> with \(d=1\) the filter sees
\(\{x(4),x(5)\}\) &mdash; a receptive field of 2 samples. With \(d=2\) it sees
\(\{x(3),x(5)\}\) &mdash; a receptive field spanning <b>3</b> samples, using the
same two weights and the same amount of arithmetic. Here \(d=1\) gives the larger
output only because this signal is increasing; the point is not the value, it is
the <b>reach</b>. Dilation widens the receptive field exponentially with depth
(\(1,2,4,8,\dots\)) at no extra parameter cost, which is how WaveNet covers
thousands of audio samples with a handful of layers.</p>
</div></details>

<details class="ans"><summary>Reveal the worked answer &mdash; SET 2</summary><div class="ansbody">
<div class="calc">x = [2, 4, 6, 8, 10],  w = [0.75, 0.5],  d = 2

y(1) = 0.75(2)  + 0.5(<span class="z">0</span>) = 1.5  + 0 = <b>1.5</b>
y(2) = 0.75(4)  + 0.5(<span class="z">0</span>) = 3.0  + 0 = <b>3.0</b>
y(3) = 0.75(6)  + 0.5(2)  = 4.5  + 1 = <b>5.5</b>
y(4) = 0.75(8)  + 0.5(4)  = 6.0  + 2 = <b>8.0</b>
y(5) = 0.75(10) + 0.5(6)  = 7.5  + 3 = <b>10.5</b>

<b>y = [1.5, 3.0, 5.5, 8.0, 10.5]</b>

(ii) x(6) = 12:
y(6) = 0.75(12) + 0.5&#183;x(4) = 9 + 0.5(8) = 9 + 4 = <b>13.0</b>

(iii) d = 1:
y(5) = 0.75(10) + 0.5&#183;x(4) = 7.5 + 0.5(8) = 7.5 + 4 = <b>11.5</b>
   vs d = 2 giving 10.5  &#8594;  difference 1.0</div>
<div class="box trap"><span class="tag">Three ways to lose these marks</span>
<ol>
<li><b>Off-by-one on the zero padding.</b> With \(d=2\) exactly the first \(d=2\)
 outputs use a zero. Write \(x(-1)\) and \(x(0)\) explicitly as 0 rather than
 silently starting at \(t=3\).</li>
<li><b>Using \(x(t-1)\) when \(d=2\).</b> The second tap is at \(t-d\), not at
 \(t-1\). \(k=2\) is the number of taps; \(d\) is the gap between them.</li>
<li><b>Making the filter non-causal.</b> \(y(t)\) may never use \(x(t+1)\). If any
 line of your working has a future index, the model is no longer a valid
 autoregressive model &mdash; and that is a conceptual error, not a slip.</li>
</ol></div>
<div class="box key"><span class="tag">The formula worth memorising</span>
<p>For a stack of dilated causal layers with filter size \(k\) and dilations
\(1,2,4,\dots,2^{L-1}\), the receptive field is</p>
<p>$$R=(k-1)\big(2^{L}-1\big)+1$$</p>
<p>With \(k=2\) and \(L=10\) layers that is 1024 samples from 10 layers &mdash; the
exponential growth is the entire argument for dilation, and quoting it answers any
&ldquo;why dilation?&rdquo; sub-part.</p></div>
</div></details>

<div class="qhead" id="q2"><span class="num">Q2</span>
 <h2 style="margin:0;border:0;padding:0">Generating a sample from a trained MADE</h2>
 <span class="marks">2 marks</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 2 makeup Q4A; the SEM 1 paper asks for the
masks themselves.</p>
<div class="box q"><span class="tag">Question</span>
<p>A trained MADE computes \(p(x_1)\), \(p(x_2\mid x_1)\), \(p(x_3\mid x_1,x_2)\),
where \(x_1\) arrives first. Show the steps for generating a new instance
\((x_1',x_2',x_3')\). The variables are binary.</p></div>
<details class="ans"><summary>Reveal the model answer</summary><div class="ansbody">
<p>MADE is an ordinary autoencoder whose weight matrices have been multiplied by
binary masks, so that output \(i\) depends only on inputs \(&lt;i\). Each output is a
Bernoulli parameter \(\hat x_i=p(x_i=1\mid x_{&lt;i})\). Sampling is
<b>sequential</b>: three forward passes for three variables.</p>
<div class="calc"><b>Step 1 &#8212; sample x&#8321;'</b>
  input:  x = [0, 0, 0]        <span class="c">(a placeholder; output 1 ignores all inputs</span>
                               <span class="c"> anyway, because its mask row is all zero)</span>
  read:   x&#770;&#8321; = p(x&#8321; = 1)
  sample: x&#8321;' ~ Bernoulli(x&#770;&#8321;)

<b>Step 2 &#8212; sample x&#8322;'</b>
  input:  x = [x&#8321;', 0, 0]      <span class="c">(feed back what you just sampled)</span>
  read:   x&#770;&#8322; = p(x&#8322; = 1 | x&#8321;')
  sample: x&#8322;' ~ Bernoulli(x&#770;&#8322;)

<b>Step 3 &#8212; sample x&#8323;'</b>
  input:  x = [x&#8321;', x&#8322;', 0]
  read:   x&#770;&#8323; = p(x&#8323; = 1 | x&#8321;', x&#8322;')
  sample: x&#8323;' ~ Bernoulli(x&#770;&#8323;)

<b>output: x' = [x&#8321;', x&#8322;', x&#8323;']</b>, one exact sample from p(x)</div>
<div class="box key"><span class="tag">Two things to add for full marks</span>
<ul>
<li><b>Why the masks make this valid:</b> the mask guarantees output \(i\) has no
 path to inputs \(\ge i\), so the value you leave at 0 cannot affect the
 conditional you read. That is why the placeholder zeros are harmless.</li>
<li><b>Why it is slow:</b> \(n\) variables need \(n\) sequential forward passes,
 each depending on the last, so generation cannot be parallelised &mdash; whereas
 training evaluates all \(n\) conditionals in <b>one</b> pass, because the true
 \(x\) is already known. Training parallel, sampling serial.</li>
</ul></div>
</div></details>

<div class="qhead" id="q3"><span class="num">Q3</span>
 <h2 style="margin:0;border:0;padding:0">The recall cluster: masks, PixelCNN variants, Parallel WaveNet</h2>
 <span class="marks">~6 marks across the papers</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 2 makeup Q3C, Q4B, Q4C, Q4D and SEM 1 Q4B.</p>
<div class="box q"><span class="tag">Questions</span>
<p><b>(a)</b> Pros and cons of using more masks in MADE.<br>
<b>(b)</b> Which version of PixelCNN gives the best receptive field?<br>
<b>(c)</b> Key architectural elements of Gated PixelCNN, and the use of each.<br>
<b>(d)</b> What advantages does PixelCNN++ offer over PixelCNN / Gated PixelCNN?<br>
<b>(e)</b> How does Parallel WaveNet alleviate the drawback of WaveNet?</p></div>
<details class="ans"><summary>Reveal the model answers</summary><div class="ansbody">
<h4>(a) More masks in MADE &mdash; three each side</h4>
<p><b>Pros.</b> <i>Order-agnostic training</i> &mdash; resampling the mask each
batch trains the network over many variable orderings, so it does not overfit to
one arbitrary order (useful when the data has no natural order).
<i>Ensembling at inference</i> &mdash; averaging the likelihood over several
orderings gives better density estimates. <i>Regularisation</i> &mdash; the
stochastic masking acts like dropout and improves generalisation.</p>
<p><b>Cons.</b> <i>Slower and harder to converge</i> &mdash; the network must fit
many orderings with one set of weights, so each individual ordering is fitted less
well, and the resampling adds gradient noise.
<i>Implementation complexity</i> &mdash; mask bookkeeping and connectivity
constraints. <i>Costlier inference if you ensemble</i> &mdash; one forward pass per
ordering.</p>
<h4>(b) Best receptive field: <b>PixelSNAIL</b></h4>
<p>It combines dilated causal convolutions with <b>masked self-attention</b>, so
any pixel can attend directly to any earlier pixel: the receptive field is the
entire preceding image, not a fixed convolutional window. Ranking the family by
receptive field: PixelCNN (blind spot) &lt; Gated PixelCNN (blind spot removed)
&lt; PixelCNN++ &lt; PixelSNAIL.</p>
<h4>(c) Gated PixelCNN &mdash; three elements</h4>
<ul>
<li><b>Two convolutional streams, vertical and horizontal.</b> The vertical stack
 covers all rows above the current pixel; the horizontal stack covers the pixels
 to its left in the current row, and receives the vertical stack's output. This
 pairing is what <b>removes the blind spot</b> of plain PixelCNN &mdash; the
 triangular region that a naively masked filter can never see.</li>
<li><b>Gated activation units</b>, \(\tanh(W_f*x)\odot\sigma(W_g*x)\). The sigmoid
 branch gates how much of the tanh branch passes through, giving the multiplicative
 interactions an LSTM has and a plain ReLU stack lacks &mdash; more expressive per
 layer, so fewer layers are needed.</li>
<li><b>Residual (skip) connections</b> in the horizontal stack, which let gradients
 reach the early layers of a deep stack and make the model trainable at depth.</li>
</ul>
<p>Add: it also supports <b>conditioning</b> on a latent or class vector \(h\) by
adding \(V^\top h\) inside the gate, which is how class-conditional generation is
done.</p>
<h4>(d) PixelCNN++ over Gated PixelCNN</h4>
<ul>
<li><b>Discretised logistic mixture likelihood</b> instead of a 256-way softmax.
 The softmax treats intensities 127 and 128 as unrelated categories and wastes
 parameters; a mixture of logistics respects that pixel values are <b>ordinal</b>,
 needs far fewer output parameters, and gives better-conditioned gradients &mdash;
 especially for the rare values a softmax barely ever sees.</li>
<li><b>Joint modelling of the three colour channels</b> with a simple linear
 dependency, rather than three separate conditional softmaxes.</li>
<li><b>Downsampling with a U-Net-style structure plus short-cut connections</b>,
 which captures long-range structure more cheaply than dilation.</li>
<li><b>Dropout regularisation</b>, which Gated PixelCNN lacked and which matters at
 this depth.</li>
</ul>
<p><b>Why Gated PixelCNN is preferred over plain PixelCNN:</b> it removes the blind
spot via the two-stream design and adds gated units, so it achieves better
likelihood with fewer layers.</p>
<h4>(e) Parallel WaveNet</h4>
<p><b>The drawback:</b> WaveNet is autoregressive, so generating one second of
audio at 16&nbsp;kHz needs 16 000 sequential forward passes. Training is fast;
<b>inference is unusably slow</b> for real-time use.</p>
<p><b>The fix &mdash; probability density distillation:</b></p>
<ol>
<li>Train the original autoregressive WaveNet as a <b>teacher</b>, by maximum
 likelihood.</li>
<li>Train a <b>student</b> that is an <b>inverse autoregressive flow</b> (IAF). An
 IAF has the mirror-image property of an autoregressive model: it can
 <b>generate in parallel</b> in one pass (every output depends on a noise vector
 \(z\), not on previously generated samples) while being slow at evaluating the
 density of external data &mdash; which does not matter here.</li>
<li>Train the student by <b>minimising the KL divergence to the teacher</b>, not on
 data. The student can cheaply sample and score its own outputs; the teacher scores
 them too; the gap is the loss.</li>
<li>At test time use only the student.</li>
</ol>
<p><b>Result:</b> roughly a <b>1000&times;</b> speed-up in sampling at comparable
audio quality.</p>
<div class="box key"><span class="tag">The symmetry worth stating</span>
<p>Autoregressive models: parallel to <i>train</i>, serial to <i>sample</i>.
Inverse autoregressive flows: serial to train on data, parallel to <i>sample</i>.
Parallel WaveNet puts each where its strength lies &mdash; the teacher trains, the
student samples. One sentence of that shape is worth several bullet points.</p></div>
</div></details>

<h2 id="close">What to carry into the exam</h2>
<div class="box key"><span class="tag">U7 in seven lines</span>
<ul>
<li>\(y(t)=w_0x(t)+w_1x(t-d)\). The second tap is at \(t-d\), and anything with
 index \(\le0\) is zero.</li>
<li>\(k\) = number of taps; \(d\) = gap between them. Never confuse them.</li>
<li>Receptive field of a dilated stack: \((k-1)(2^L-1)+1\).</li>
<li>All autoregressive models: parallel training, <b>serial</b> sampling.</li>
<li>Gated PixelCNN = two streams (kills the blind spot) + gated units + residuals.</li>
<li>PixelCNN++ = discretised logistic mixture instead of a 256-way softmax.</li>
<li>Parallel WaveNet = IAF student distilled from an autoregressive teacher,
 ~1000&times; faster sampling.</li>
</ul></div>
'''
