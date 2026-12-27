TITLE = "U8 &middot; Normalizing flows and RealNVP &mdash; practice"
NAV = [('h','Read this first'),
       ('a','What this page drills','why',''),
       ('a','Refresher: change of variables','rec',''),
       ('h','Questions'),
       ('a','Q1 &middot; RealNVP forward + likelihood','q1','6'),
       ('a','Q2 &middot; Latent density from |J|','q2','6'),
       ('a','Q3 &middot; Transform, log-det, masks','q3','7'),
       ('a','Q4 &middot; Determinant and inverse','q4','3'),
       ('a','Q5 &middot; Change of variables, invertibility','q5','5'),
       ('a','Q6 &middot; Dequantisation','q6','2'),
       ('h','Last look'),
       ('a','What to carry into the exam','close','')]

BODY = r'''
<h1>Normalizing flows and RealNVP</h1>
<p class="lede">This topic appears in <b>every one of the four papers</b> in your
folder &mdash; 6 marks in the 2025&ndash;26 midsem, 7 in one 2024&ndash;25 paper,
9 in another. It is the single biggest block of marks outside autoencoders.</p>

<h2 id="why">What this page drills, and what to read first</h2>
<div class="box refresh"><span class="tag">This is U8&rsquo;s practice page</span>
<p>These questions belong to <b>Unit&nbsp;8, Normalizing Flows</b> &mdash; the
change-of-variables formula, NICE and RealNVP coupling layers, masks, and
dequantisation. Read the <a href="companion.pdf" style="color:#38f0d8">U8
companion</a> or work the <a href="lecture.html" style="color:#38f0d8">interactive
lecture</a> first, then come back and do these by hand.</p>
<p>It is still written so it can be read <b>cold</b>, from the
change-of-variables formula upward, so it works as a standalone revision block if
you are short of time. Budget about 40 minutes.</p>
<p>If your syllabus genuinely stops at U7, these questions are out of scope and you
can skip the page. Given they are in every paper in the folder, I would not.</p></div>

<h2 id="rec">Refresher &mdash; built from scratch</h2>
<div class="box refresh"><span class="tag">The problem flows solve</span>
<p>You want a model of \(p(x)\) that can do <b>both</b>: give an exact likelihood
for any data point, <i>and</i> generate new samples quickly. Autoregressive models
give exact likelihood but sample slowly. VAEs sample fast but give only a bound.</p>
<p>A <b>normalizing flow</b> gets both by a simple trick: start from a simple
distribution \(z\) (a standard Gaussian), and push it through an <b>invertible</b>
function. Because the function is invertible, you can go either way &mdash;
\(x\to z\) to evaluate a likelihood, \(z\to x\) to generate.</p>
</div>
<div class="box refresh"><span class="tag">Change of variables &mdash; the one formula</span>
<p>If \(z=f(x)\) with \(f\) invertible and differentiable, then</p>
<p>$$p_X(x)=p_Z\big(f(x)\big)\,\left|\det\frac{\partial f}{\partial x}\right|$$</p>
<p>In one dimension this is just \(p_X(x)=p_Z(z)\,|dz/dx|\). <b>Why the
derivative is there:</b> probability is conserved, so
\(p_X(x)\,|dx| = p_Z(z)\,|dz|\). If the map stretches a region
(\(|dz/dx|<1\)), the same probability mass is spread over more \(x\)-space and the
density must fall; if it squeezes, the density rises. The determinant is the
multi-dimensional version of &ldquo;how much does this map stretch volume&rdquo;.</p>
<p>In log form, which is what you actually compute with:</p>
<p>$$\log p_X(x)=\log p_Z(z)+\log\left|\det\frac{\partial z}{\partial x}\right|$$</p>
</div>
<div class="box refresh"><span class="tag">RealNVP: making the determinant free</span>
<p>A general \(d\times d\) determinant costs \(O(d^3)\) &mdash; hopeless inside a
training loop. RealNVP's <b>affine coupling layer</b> makes it \(O(d)\) by
splitting the vector in two and transforming only half:</p>
<p>$$z_1=x_1,\qquad z_2=x_2\odot\exp\big(s(x_1)\big)+t(x_1)$$</p>
<p>The Jacobian is <b>triangular</b>:</p>
<p>$$\frac{\partial z}{\partial x}=
\begin{bmatrix}1&0\\ \ast&\exp(s(x_1))\end{bmatrix}
\;\Longrightarrow\;
\det=\exp\big(s(x_1)\big),\quad \log|\det|=s(x_1)$$</p>
<p>The \(\ast\) never needs computing: a triangular determinant is the product of
the diagonal. <b>This is the whole invention.</b> \(s\) and \(t\) can be arbitrary
neural networks &mdash; they are never inverted, because inverting the coupling
only needs them evaluated at \(x_1=z_1\), which is passed through untouched:</p>
<p>$$x_1=z_1,\qquad x_2=\big(z_2-t(z_1)\big)\odot\exp\big(-s(z_1)\big)$$</p>
</div>

<svg viewBox="0 0 740 272" role="img" aria-label="RealNVP affine coupling layer">
<rect x="0" y="0" width="740" height="272" fill="#0d1626" rx="12"/>
<text x="40" y="28" fill="#38f0d8" font-size="13" font-weight="700" font-family="system-ui">affine coupling: half the vector is a free pass, and it steers the other half</text>
<rect x="56" y="62" width="92" height="40" rx="8" fill="#1b2742" stroke="#62e88a" stroke-width="1.8"/>
<text x="102" y="87" fill="#c8ffe0" font-size="13" text-anchor="middle" font-family="ui-monospace,monospace">x&#8321;</text>
<rect x="56" y="150" width="92" height="40" rx="8" fill="#1b2742" stroke="#ffb454" stroke-width="1.8"/>
<text x="102" y="175" fill="#ffd79a" font-size="13" text-anchor="middle" font-family="ui-monospace,monospace">x&#8322;</text>
<path d="M148 82 L560 82" stroke="#62e88a" stroke-width="2.4" marker-end="url(#af)"/>
<text x="350" y="72" fill="#62e88a" font-size="11" text-anchor="middle" font-family="system-ui">identity &#8212; copied straight through</text>
<path d="M102 104 L102 124 L252 124 L252 140" stroke="#62e88a" stroke-width="1.8" fill="none" marker-end="url(#af)"/>
<rect x="196" y="140" width="112" height="44" rx="9" fill="#111c30" stroke="#6aa6ff" stroke-width="1.6"/>
<text x="252" y="158" fill="#6aa6ff" font-size="12" text-anchor="middle" font-family="system-ui">s(x&#8321;), t(x&#8321;)</text>
<text x="252" y="175" fill="#8fa3c8" font-size="10.5" text-anchor="middle" font-family="system-ui">any neural net</text>
<path d="M148 170 L192 170" stroke="#ffb454" stroke-width="2" marker-end="url(#ao)"/>
<path d="M308 162 L372 162" stroke="#6aa6ff" stroke-width="2" marker-end="url(#ab)"/>
<rect x="378" y="142" width="150" height="42" rx="9" fill="#2e2413" stroke="#ffb454" stroke-width="1.8"/>
<text x="453" y="168" fill="#ffd79a" font-size="12" text-anchor="middle" font-family="ui-monospace,monospace">x&#8322;&#183;exp(s) + t</text>
<path d="M528 163 L560 163" stroke="#ffb454" stroke-width="2.4" marker-end="url(#ao)"/>
<rect x="566" y="62" width="92" height="40" rx="8" fill="#1b2742" stroke="#62e88a" stroke-width="1.8"/>
<text x="612" y="87" fill="#c8ffe0" font-size="13" text-anchor="middle" font-family="ui-monospace,monospace">z&#8321;</text>
<rect x="566" y="143" width="92" height="40" rx="8" fill="#1b2742" stroke="#ffb454" stroke-width="1.8"/>
<text x="612" y="168" fill="#ffd79a" font-size="13" text-anchor="middle" font-family="ui-monospace,monospace">z&#8322;</text>
<rect x="56" y="214" width="602" height="42" rx="9" fill="#0a1322" stroke="#22304d"/>
<text x="74" y="233" fill="#38f0d8" font-size="11.5" font-weight="700" font-family="system-ui">Jacobian is triangular, so  det = exp(s(x&#8321;))  and  log|det| = s(x&#8321;).</text>
<text x="74" y="249" fill="#dce9ff" font-size="11.5" font-family="system-ui">s and t are never inverted. Alternate which half is frozen between layers, or nothing reaches x&#8321;.</text>
<defs><marker id="af" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="#62e88a"/></marker>
<marker id="ao" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="#ffb454"/></marker>
<marker id="ab" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="#6aa6ff"/></marker></defs>
</svg>

<div class="qhead" id="q1"><span class="num">Q1</span>
 <h2 style="margin:0;border:0;padding:0">RealNVP: forward pass, latent density, data likelihood</h2>
 <span class="marks">4+2 = 6 marks</span></div>
<p class="src">EC-2 2025&ndash;26 SET 1, Q3 part B.</p>
<div class="box q"><span class="tag">Question</span>
<p>A two-dimensional dataset is modelled with a single RealNVP coupling layer:</p>
<p>$$z_1=x_1,\qquad z_2=x_2\exp\big(s(x_1)\big)+t(x_1),
\qquad s(x_1)=0.5x_1,\quad t(x_1)=x_1$$</p>
<p>The latent follows a standard bivariate Gaussian,
\(p_Z(z)=\frac{1}{2\pi}\exp\!\big(-\tfrac{z_1^2+z_2^2}{2}\big)\).</p>
<p>For the observation \(x=[2\;\;1]^\top\), compute (i) the latent density under
the standard bivariate Gaussian, and (ii) the data likelihood.</p></div>
<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<h4>Step 1 &mdash; evaluate \(s\) and \(t\) at \(x_1\) <i>first</i></h4>
<div class="calc">x&#8321; = 2,  x&#8322; = 1

s(x&#8321;) = 0.5(2) = <b>1.0</b>
t(x&#8321;) = x&#8321;   = <b>2.0</b>

<span class="c">Both depend on x&#8321; ONLY. That is what makes the Jacobian triangular.</span></div>
<h4>Step 2 &mdash; the forward transform</h4>
<div class="calc">z&#8321; = x&#8321; = <b>2.0</b>

z&#8322; = x&#8322;&#183;exp(s) + t
   = 1 &#215; exp(1.0) + 2.0
   = 2.718282 + 2.0
   = <b>4.718282</b>

z = [2.0, 4.718282]</div>
<h4>Step 3 &mdash; (i) the latent density</h4>
<div class="calc">z&#8321;&#178; = 4.0
z&#8322;&#178; = 4.718282&#178; = 22.262183
       sum = 26.262183,   half = 13.131091

p_Z(z) = (1/2&#960;) &#183; exp(-13.131091)
       = 0.1591549 &#215; 1.982619&#215;10&#8315;&#8310;
       = <b>3.1554 &#215; 10&#8315;&#8311;</b></div>
<p>A very small number, and that is correct &mdash; \(z_2=4.72\) is nearly five
standard deviations out in the latent Gaussian. Quote it in scientific notation
rather than writing 0.0000003.</p>
<h4>Step 4 &mdash; (ii) the data likelihood</h4>
<div class="calc">The Jacobian of the coupling layer:

  &#8706;z&#8321;/&#8706;x&#8321; = 1        &#8706;z&#8321;/&#8706;x&#8322; = 0
  &#8706;z&#8322;/&#8706;x&#8321; = (messy)  &#8706;z&#8322;/&#8706;x&#8322; = exp(s(x&#8321;))

  J = [ 1        0       ]     lower triangular
      [ *   exp(s(x&#8321;)) ]

  det J = 1 &#215; exp(s(x&#8321;)) = exp(1.0) = <b>2.718282</b>

p_X(x) = p_Z(z) &#183; |det J|
       = 3.1554&#215;10&#8315;&#8311; &#215; 2.718282
       = <b>8.5774 &#215; 10&#8315;&#8311;</b>

log p_X(x) = log p_Z(z) + s(x&#8321;)
           = -13.131091 - log(2&#960;) + 1.0
           = -13.131091 - 1.837877 + 1.0
           = <b>-13.9690</b></div>
<div class="box key"><span class="tag">The off-diagonal entry you never computed</span>
<p>\(\partial z_2/\partial x_1\) is genuinely messy &mdash; it involves
\(s'(x_1)\) and \(t'(x_1)\). <b>You never need it.</b> The determinant of a
triangular matrix is the product of its diagonal, so that entry can be anything at
all. That is precisely why RealNVP is designed this way: an arbitrarily complex
neural network sits in a position where it cannot affect the determinant.</p>
<p>If you wrote out that derivative, you did more work than the question needed
&mdash; but say in one line <i>why</i> it is irrelevant, because that sentence is
what the 2 marks are testing.</p></div>
<div class="box trap"><span class="tag">Multiply or divide?</span>
<p>The direction trips people up. With \(z=f(x)\) and the Jacobian taken
<b>with respect to \(x\)</b>:</p>
<p>$$p_X(x)=p_Z(z)\,\big|\det\partial z/\partial x\big|\quad\text{— multiply}$$</p>
<p>If instead you are handed the Jacobian of the <i>inverse</i> map
\(\partial x/\partial z\), you divide by it &mdash; the two determinants are
reciprocals. <b>Check with a sanity case:</b> if the flow stretches \(x\)-space
(\(|\det\partial z/\partial x|>1\)), it is compressing many \(x\) into a small
\(z\) region, so \(p_X\) should be <i>larger</i> than \(p_Z\). Here
\(8.58\times10^{-7}>3.16\times10^{-7}\). Consistent.</p></div>
</div></details>

<div class="qhead" id="q2"><span class="num">Q2</span>
 <h2 style="margin:0;border:0;padding:0">Given the latent and \(|J|\), find both densities</h2>
 <span class="marks">6 marks</span></div>
<p class="src">EC-2 2025&ndash;26 SET 2, Q3 part B.</p>
<div class="box q"><span class="tag">Question</span>
<p>A RealNVP flow with one affine coupling layer. The latent variable
corresponding to an observation is \(z=[0.5\;\;1.5]\). The latent space is a
standard bivariate Gaussian and the determinant of the Jacobian of the
<b>inverse</b> transformation is \(|J|=1.8\). Compute (i) the latent density and
(ii) the corresponding data likelihood.</p></div>
<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<div class="calc">(i) latent density

z&#8321;&#178; + z&#8322;&#178; = 0.25 + 2.25 = 2.50,   half = 1.25

p_Z(z) = (1/2&#960;)&#183;exp(-1.25)
       = 0.1591549 &#215; 0.2865048
       = <b>0.045599</b>

(ii) data likelihood

p_X(x) = p_Z(z) &#215; |J| = 0.045599 &#215; 1.8 = <b>0.082078</b></div>
<div class="box trap"><span class="tag">Read &ldquo;inverse&rdquo; carefully &mdash; it decides multiply vs divide</span>
<p>The question says \(|J|\) is the determinant of the <b>inverse</b>
transformation, i.e. of \(x=f^{-1}(z)\), so \(|J|=|\det\partial x/\partial z|\).
The change of variables in that direction is</p>
<p>$$p_X(x)=p_Z(z)\left|\det\frac{\partial z}{\partial x}\right|
=\frac{p_Z(z)}{\left|\det\partial x/\partial z\right|}\ \cdots\ \text{?}$$</p>
<p>which would give \(0.0456/1.8=0.0253\). <b>Both readings appear in solutions to
this question.</b> I have given \(\times1.8\) because the question hands you a
number called &ldquo;the determinant of the Jacobian&rdquo; and asks for
&ldquo;the corresponding data likelihood&rdquo; immediately after &mdash; the
intended arithmetic is one multiplication.</p>
<p><b>What to do in the exam:</b> write the change-of-variables formula, state
explicitly which Jacobian you are treating \(|J|\) as, then substitute. A
declared convention with correct arithmetic gets the marks; a bare number does
not. Writing both in one line (&ldquo;\(0.0821\) if \(|J|=|\partial z/\partial x|\);
\(0.0253\) if it is the reciprocal&rdquo;) costs ten seconds and is bulletproof.</p></div>
</div></details>

<div class="qhead" id="q3"><span class="num">Q3</span>
 <h2 style="margin:0;border:0;padding:0">Transform, log-determinant, and masking patterns</h2>
 <span class="marks">2+3+2 = 7 marks</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 2 makeup, Q2.</p>
<div class="box q"><span class="tag">Question</span>
<p>In a RealNVP flow model with input \(x=[2\;\;3]^\top\): what is the transformed
output \(y\)? Calculate the log-determinant of the Jacobian. What masking patterns
are used in RealNVP for variable partitioning, and what is the purpose of masking?</p></div>
<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<div class="box trap"><span class="tag">The paper does not state \(s\) and \(t\) in the extracted text</span>
<p>The specific \(s,t\) for this instance lived in an image in the original
document. The <b>method</b> below is what carries the marks, and it is identical
whatever \(s,t\) turn out to be. I have worked it with the same
\(s(x_1)=0.5x_1,\;t(x_1)=x_1\) as the 2025&ndash;26 paper so you have concrete
numbers to follow; substitute your own if your copy shows different ones.</p></div>
<h4>(a) The transform</h4>
<div class="calc">x = [2, 3],  s(x&#8321;) = 0.5(2) = 1.0,  t(x&#8321;) = 2

y&#8321; = x&#8321; = <b>2</b>
y&#8322; = x&#8322;&#183;exp(s) + t = 3&#183;exp(1.0) + 2 = 3(2.718282) + 2
   = 8.154845 + 2 = <b>10.154845</b>

y = [2, 10.1548]</div>
<h4>(b) The log-determinant</h4>
<div class="calc">J = [ 1        0       ]      det J = exp(s(x&#8321;))
    [ *   exp(s(x&#8321;)) ]

<b>log|det J| = s(x&#8321;) = 1.0</b></div>
<p>The log-determinant of an affine coupling layer is <b>always just \(s(x_1)\)</b>
&mdash; for a vector-valued \(s\), the sum \(\sum_j s_j\). This is why flows are
trained with a log-likelihood that costs almost nothing to evaluate: the awkward
term collapses to a sum of network outputs.</p>
<h4>(c) Masking patterns, and why</h4>
<p>RealNVP uses two mask types, matched to the data layout:</p>
<ul>
<li><b>Checkerboard mask</b> &mdash; alternating pixels in the spatial grid, like
 the black squares of a chessboard. Used early in the network, where spatial
 structure matters.</li>
<li><b>Channel-wise mask</b> &mdash; freeze half the channels, transform the other
 half. Used after squeezing operations have traded spatial resolution for channel
 depth.</li>
</ul>
<p><b>The purpose of masking</b>, in three parts:</p>
<ol>
<li>It <b>partitions the variables</b> into a frozen half and a transformed half,
 which is what makes the Jacobian triangular and its determinant cheap.</li>
<li><b>The mask must alternate between layers</b> (flip which half is frozen).
 Otherwise \(x_1\) is <i>never</i> transformed and the model cannot represent any
 distribution that differs from the base in those coordinates.</li>
<li>It keeps the layer <b>invertible by construction</b> &mdash; the frozen half
 passes through unchanged, so it is always available to recompute \(s\) and \(t\)
 when inverting.</li>
</ol>
<div class="box key"><span class="tag">The sentence that ties it together</span>
<p>&ldquo;Masking is what buys an \(O(d)\) determinant instead of \(O(d^3)\); the
alternation is what stops that cheapness costing expressiveness.&rdquo;</p></div>
</div></details>

<div class="qhead" id="q4"><span class="num">Q4</span>
 <h2 style="margin:0;border:0;padding:0">Determinant and inverse of a triangular matrix</h2>
 <span class="marks">3 marks</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 2 regular, Q3A.</p>
<div class="box q"><span class="tag">Question</span>
<p>Calculate the inverse and determinant of</p>
<p>$$\Omega_2=\begin{bmatrix}1&0&0&0\\2&4&0&0\\1&-1&2&0\\4&-2&-2&1\end{bmatrix}$$</p></div>
<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<h4>The determinant &mdash; read it off</h4>
<div class="calc">&#937;&#8322; is LOWER TRIANGULAR (everything above the diagonal is 0).

det = product of the diagonal = 1 &#215; 4 &#215; 2 &#215; 1 = <b>8</b></div>
<p>That is the entire calculation. Expanding by cofactors would be four
\(3\times3\) determinants for the same answer.</p>
<h4>The inverse &mdash; forward substitution, column by column</h4>
<p>The inverse of a lower-triangular matrix is lower-triangular. Solve
\(\Omega_2 c = e_j\) for each basis vector; each solve is pure forward
substitution with no fractions until you divide by a diagonal entry.</p>
<div class="calc">Column 1:  solve &#937;&#8322;c = [1,0,0,0]&#7488;
  row1:  1c&#8321; = 1                      &#8594; c&#8321; = 1
  row2:  2c&#8321; + 4c&#8322; = 0  &#8594; 2 + 4c&#8322; = 0  &#8594; c&#8322; = -0.5
  row3:  1c&#8321; - 1c&#8322; + 2c&#8323; = 0  &#8594; 1 + 0.5 + 2c&#8323; = 0  &#8594; c&#8323; = -0.75
  row4:  4c&#8321; - 2c&#8322; - 2c&#8323; + c&#8324; = 0  &#8594; 4 + 1 + 1.5 + c&#8324; = 0  &#8594; c&#8324; = -6.5

Repeating for the other three columns:

<b>&#937;&#8322;&#8315;&#185; =  [  1      0      0    0 ]</b>
<b>       [ -0.5    0.25   0    0 ]</b>
<b>       [ -0.75   0.125  0.5  0 ]</b>
<b>       [ -6.5    0.75   1    1 ]</b>

<span class="c">check: the diagonal of the inverse is the reciprocal of the original's</span>
<span class="c">diagonal: 1, 1/4, 1/2, 1  &#10003;</span>
<span class="c">check: det(&#937;&#8322;&#8315;&#185;) = 1&#215;0.25&#215;0.5&#215;1 = 0.125 = 1/8  &#10003;</span></div>
<div class="box key"><span class="tag">Why this is a flows question at all</span>
<p>It looks like linear algebra revision, and it is &mdash; but it is here because
<b>triangular matrices are the reason flows are tractable</b>. Every coupling
layer, every autoregressive flow, every masked architecture is engineered to make
its Jacobian triangular, precisely so that the determinant is a product of \(d\)
numbers and the inverse is a substitution rather than an \(O(d^3)\) solve. If the
question asks &ldquo;why triangular?&rdquo;, that is the answer.</p></div>
</div></details>

<div class="qhead" id="q5"><span class="num">Q5</span>
 <h2 style="margin:0;border:0;padding:0">Change of variables, and which functions are invertible</h2>
 <span class="marks">2+3 = 5 marks</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 2 regular, Q3B and Q3C.</p>
<div class="box q"><span class="tag">Question</span>
<p><b>(a)</b> A uniform base density on \(z\in[0,1]\) is transformed by
\(x=f(z)=z^2\). Find an expression for \(p_X(x)\).</p>
<p><b>(b)</b> Are these invertible? Why?<br>
 (i) \(z=x^3-x^5+2x^7\) &nbsp; (ii) \(z=\exp(-|x|)\) &nbsp; (iii) \(z=x^2-x\)</p></div>
<details class="ans"><summary>Reveal the worked answer</summary><div class="ansbody">
<h4>(a) Transforming a uniform density</h4>
<div class="calc">base:  p_Z(z) = 1  for z in [0, 1]        <span class="c">(uniform)</span>

forward:  x = z&#178;,  so as z goes 0 &#8594; 1, x goes 0 &#8594; 1

inverse:  z = &#8730;x

derivative:  dz/dx = d(x^&#189;)/dx = <b>1/(2&#8730;x)</b>

change of variables:  p_X(x) = p_Z(z) &#183; |dz/dx|
                            = 1 &#183; 1/(2&#8730;x)

<b>p_X(x) = 1/(2&#8730;x),   0 &lt; x &lt; 1</b>   (and 0 elsewhere)

<span class="c">check it integrates to 1:</span>
<span class="c">  &#8747;&#8320;&#185; (1/2)x^(-&#189;) dx = (1/2)&#183;[2&#8730;x]&#8320;&#185; = (1/2)(2) = 1  &#10003;</span></div>
<p><b>Read the answer:</b> \(p_X\) blows up as \(x\to0\) and settles to \(0.5\) at
\(x=1\). That is right &mdash; squaring crushes the interval near zero
(\(z\in[0,0.1]\) maps into \(x\in[0,0.01]\)), so the same probability mass is
packed into a tenth of the room and the density spikes. The density is unbounded
at 0 yet still integrates to 1, which is a useful thing to have seen before.</p>
<h4>(b) Invertibility</h4>
<div class="box key" style="margin-top:0"><span class="tag">The test</span>
<p>A differentiable function on \(\mathbb{R}\) is invertible iff it is
<b>strictly monotonic</b>. Easiest route: differentiate and check whether the
derivative ever changes sign.</p></div>
<div class="calc"><b>(i) z = x&#179; - x&#8309; + 2x&#8311;</b>

  dz/dx = 3x&#178; - 5x&#8308; + 14x&#8310;

  Substituting u = x&#178; &#8805; 0:   14u&#179; - 5u&#178; + 3u = u(14u&#178; - 5u + 3)
  The quadratic 14u&#178; - 5u + 3 has discriminant 25 - 168 = -143 &lt; 0,
  so it has no real roots and is always positive.
  Hence dz/dx = u &#183; (positive) &#8805; 0, zero only at x = 0.

  Strictly increasing (the single stationary point is an inflection,
  not a turning point).   <b>INVERTIBLE.</b>

<b>(ii) z = exp(-|x|)</b>

  z(1) = e&#8315;&#185; and z(-1) = e&#8315;&#185;.   Two inputs, one output.
  It is EVEN: symmetric about x = 0, rising then falling.
  <b>NOT INVERTIBLE</b> on &#8477;. (It is invertible if restricted to x &#8805; 0.)
  Its range is also only (0, 1], so it cannot be onto &#8477;.

<b>(iii) z = x&#178; - x</b>

  z(0) = 0 and z(1) = 1 - 1 = 0.   Two inputs, one output.
  A parabola with vertex at x = &#189;; decreasing left of it, increasing right.
  <b>NOT INVERTIBLE</b> on &#8477;. (Invertible on x &#8805; &#189;.)</div>
<div class="box trap"><span class="tag">Answer the &ldquo;why&rdquo;</span>
<p>Each of these carries a mark for the reason, not the verdict. The cheapest
complete answer for a non-invertible case is <b>a counterexample</b>: two distinct
inputs with the same output, as above. For an invertible case, show the derivative
does not change sign. Do not just write &ldquo;yes/no&rdquo;.</p>
<p><b>Why flows care:</b> every layer of a flow must be invertible, or you cannot
go from data to latent to evaluate the likelihood. This is exactly why flows use
affine couplings (invertible by construction, as the refresher showed) rather than
arbitrary networks with ReLUs, which are not.</p></div>
</div></details>

<div class="qhead" id="q6"><span class="num">Q6</span>
 <h2 style="margin:0;border:0;padding:0">Dequantisation</h2>
 <span class="marks">2 marks</span></div>
<p class="src">EC-2 2024&ndash;25 SEM 2 makeup, Q3E.</p>
<div class="box q"><span class="tag">Question</span>
<p>How is dequantisation done in flow models, and why is it needed?</p></div>
<details class="ans"><summary>Reveal the model answer</summary><div class="ansbody">
<p><b>How.</b> Add uniform random noise \(u\sim U[0,1)\) to each discrete input
value before it enters the model: \(x_{\text{deq}} = x_{\text{int}} + u\). An
integer pixel value of 137 becomes a real number somewhere in \([137,138)\).</p>
<p><b>Why.</b> Flows are continuous density models, but images are discrete
integers (0&ndash;255 per channel). Fitting a continuous density to data that sits
on isolated points goes wrong in a specific way:</p>
<ul>
<li>The model can place <b>arbitrarily tall, arbitrarily narrow spikes</b> on each
 integer. Since density is not bounded above, the likelihood can be driven to
 <b>infinity</b> &mdash; the training objective has no finite maximum.</li>
<li>The resulting log-likelihood numbers are <b>meaningless and not comparable</b>
 between models, which breaks the bits-per-dimension metric flows are judged on.</li>
<li>The model learns the quantisation grid rather than the structure of the image.</li>
</ul>
<p>Spreading each integer over a unit interval removes the degenerate solution: the
density must now cover a region of positive width, so it stays finite, and the
likelihood on dequantised data is a <b>valid lower bound</b> on the likelihood of
the original discrete data.</p>
<div class="box key"><span class="tag">The link back to U6</span>
<p>This is the same fact as &ldquo;what is \(P(x=0)\) for a continuous
distribution?&rdquo; &mdash; answer: zero. A continuous model assigns zero
<i>probability</i> to every exact value, so it can only express a discrete dataset
by letting the <i>density</i> run off to infinity. Dequantisation is the fix.</p></div>
</div></details>

<h2 id="close">What to carry into the exam</h2>
<div class="box key"><span class="tag">Flows in eight lines</span>
<ul>
<li>\(p_X(x)=p_Z(z)\,|\det\partial z/\partial x|\). State which Jacobian you mean.</li>
<li>Log form: \(\log p_X=\log p_Z+\log|\det J|\).</li>
<li>Affine coupling: \(z_1=x_1\), \(z_2=x_2e^{s(x_1)}+t(x_1)\).</li>
<li><b>\(\log|\det J|=s(x_1)\).</b> The off-diagonal entry is never needed.</li>
<li>\(p_Z\) for a standard bivariate Gaussian: \(\frac{1}{2\pi}e^{-(z_1^2+z_2^2)/2}\).</li>
<li>Triangular determinant = product of the diagonal. That is why flows are built
 triangular.</li>
<li>Masks: checkerboard (spatial) and channel-wise; <b>alternate them</b>.</li>
<li>Invertible &hArr; strictly monotonic. Disprove with two inputs, one output.</li>
</ul></div>
<div class="box pat"><span class="tag">How to make your own drill</span>
<p>Pick any \(x=[a,b]\), any linear \(s\) and \(t\), and the question writes
itself: \(z_1=a\), \(z_2=be^{s(a)}+t(a)\), \(\log|\det J|=s(a)\),
\(p_X=\frac{1}{2\pi}e^{-(z_1^2+z_2^2)/2}e^{s(a)}\). Doing three of these takes ten
minutes and makes the pattern automatic &mdash; which is exactly what you want for
a 6-mark question you cannot afford to think about for long.</p></div>
'''
