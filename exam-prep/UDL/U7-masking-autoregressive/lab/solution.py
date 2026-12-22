"""
UDL Unit 7 -- Masking-Based Autoregressive Models
=================================================

You will build MADE's masks and PROVE they work by looking at the
Jacobian; break them on purpose to see the model cheat; measure the
receptive field of plain and dilated causal convolutions; and find
PixelCNN's blind spot yourself, then watch two streams close it.

    python3 lab.py              # your version
    python3 lab.py --solution   # the worked answers

With nothing filled in you should see 0 passed and every check FAILing.
"""
import sys, numpy as np

SOLUTION = "--solution" in sys.argv
np.set_printoptions(precision=4, suppress=True, linewidth=150)


# ===================================================================
#  PART 1 -- MADE
# ===================================================================

def input_mask(m_hidden, D):
    """M1[k,j] = 1 if hidden unit k may read input x_j.

    The rule is  m(k) >= j,  where input x_j has degree j (1-based).
    m_hidden is an array of hidden degrees, length H.
    Return an (H, D) float array of 0s and 1s.
    """
    if SOLUTION:
        deg = np.arange(1, D+1)
        return (m_hidden[:, None] >= deg[None, :]).astype(float)
    # TODO: compare each hidden degree against each input degree.
    pass


def output_mask(m_hidden, D):
    """M2[i,k] = 1 if output x_hat_i may read hidden unit k.

    The rule is  i > m(k)  -- and the > is STRICT. Return (D, H).
    """
    if SOLUTION:
        deg = np.arange(1, D+1)
        return (deg[:, None] > m_hidden[None, :]).astype(float)
    # TODO: one line, and mind the strict inequality.
    pass


def jacobian(W1, M1, W2, M2):
    """The Jacobian d(x_hat_i)/d(x_j) of the masked LINEAR network.

        x_hat = (W2 * M2) @ (W1 * M1) @ x

    so the Jacobian is just that product of masked matrices.
    (* is elementwise; @ is matrix multiply.)
    """
    if SOLUTION:
        return (W2 * M2) @ (W1 * M1)
    # TODO: mask both weight matrices, then multiply.
    pass


def is_strictly_lower_triangular(J, tol=1e-12):
    """True if every entry on OR ABOVE the diagonal is (near) zero."""
    if SOLUTION:
        return bool(np.abs(np.triu(J)).max() < tol)
    # TODO: np.triu takes the upper triangle INCLUDING the diagonal.
    pass


# ===================================================================
#  PART 2 -- CAUSAL CONVOLUTIONS
# ===================================================================

def receptive_field_plain(L, k):
    """Receptive field of L stacked plain causal convs of width k."""
    if SOLUTION:
        return L*(k-1) + 1
    # TODO: each layer adds k-1.
    pass


def receptive_field_dilated(L, k):
    """Receptive field of L stacked causal convs with dilations
    1, 2, 4, ..., 2^(L-1)."""
    if SOLUTION:
        return (k-1)*(2**L - 1) + 1
    # TODO: the dilations are the binary place values.
    pass


def reach_1d(dilations, k, N=260):
    """Which input positions can influence the output at position N-1?

    Walk BACKWARDS through the stack. Start with {N-1}. For each layer,
    from the last to the first, a position i can be reached from
    i, i-d, i-2d, ..., i-(k-1)*d  (causal: only backwards).
    Return a boolean array of length N.
    """
    if SOLUTION:
        reach = np.zeros(N, bool); reach[N-1] = True
        for d in reversed(dilations):
            new = np.zeros(N, bool)
            for i in np.nonzero(reach)[0]:
                for t in range(k):
                    j = i - t*d
                    if j >= 0: new[j] = True
            reach = new
        return reach
    # TODO: start at the output, walk the layers backwards.
    pass


# ===================================================================
#  PART 3 -- PIXELCNN
# ===================================================================

def pixelcnn_mask(k, kind):
    """A k x k PixelCNN mask. kind is 'A' or 'B'.

    Both zero everything AFTER the centre in raster order: rows below
    the centre row, and columns right of centre on the centre row.
    Mask A additionally zeroes the CENTRE tap itself.
    """
    if SOLUTION:
        c = k//2
        M = np.ones((k, k))
        for i in range(k):
            for j in range(k):
                if i > c or (i == c and j > c): M[i, j] = 0
        if kind == 'A': M[c, c] = 0
        return M
    # TODO: raster order says what comes "after" the centre.
    pass


def single_stack_reach(L, k, N):
    """Which pixels can influence the prediction at the centre of an
    N x N grid, after L masked convs (mask A in the FIRST layer)?

    Walk backwards as in reach_1d. From a position (y,x) you can reach
    (y+di, x+dj) for di in -c..0, dj in -c..c, EXCLUDING anything at or
    after the centre in raster order (di==0 and dj>0), and excluding
    (0,0) itself in the first layer (mask A).
    Return an (N,N) boolean array.
    """
    if SOLUTION:
        c = k//2; cy = cx = N//2
        reach = np.zeros((N, N), bool); reach[cy, cx] = True
        for layer in range(L):
            first = (layer == L-1)         # walking backwards
            new = np.zeros((N, N), bool)
            for (y, x) in zip(*np.nonzero(reach)):
                for di in range(-c, 1):
                    for dj in range(-c, c+1):
                        if di == 0 and dj > 0: continue
                        if first and di == 0 and dj == 0: continue
                        yy, xx = y+di, x+dj
                        if 0 <= yy < N and 0 <= xx < N: new[yy, xx] = True
            reach = new
        return reach
    # TODO: same backwards walk, now in two dimensions.
    pass


def two_stream_reach(L, k, N):
    """The Gated PixelCNN reachable set.

    The VERTICAL stack covers every row strictly above, in a cone of
    half-width L*c. The HORIZONTAL stack covers the current row to the
    left, up to L*c back, and reads the vertical stack.
    Return an (N,N) boolean array (what the horizontal stack sees).
    """
    if SOLUTION:
        c = k//2; cy = cx = N//2
        r = np.zeros((N, N), bool)
        for x in range(max(cx-L*c, 0), cx): r[cy, x] = True
        for y in range(max(cy-L*c, 0), cy):
            for x in range(max(cx-L*c, 0), min(cx+L*c+1, N)): r[y, x] = True
        return r
    # TODO: two rectangles -- rows above, and the current row to the left.
    pass


def causal_set(N):
    """Every pixel strictly BEFORE the centre in raster order."""
    cy = cx = N//2
    t = np.zeros((N, N), bool)
    for y in range(N):
        for x in range(N):
            if y < cy or (y == cy and x < cx): t[y, x] = True
    return t


def count_blind(reach, N):
    """Pixels that are causal, inside the reachable set's own bounding
    box, and NOT reached. Returns (blind, leaked)."""
    true = causal_set(N)
    ys, xs = np.nonzero(reach)
    if len(ys) == 0: return (0, 0)
    box = np.zeros((N, N), bool)
    box[ys.min():ys.max()+1, xs.min():xs.max()+1] = True
    return (int((true & box & ~reach).sum()), int((reach & ~true).sum()))


# ===================================================================
#  EXPERIMENTS
# ===================================================================

def safe(fn, *a, **kw):
    try: return fn(*a, **kw)
    except Exception: return None

PASS = FAILED = 0
def check(label, cond):
    global PASS, FAILED
    try: cond = cond is not None and bool(cond)
    except Exception: cond = False
    if cond is True: PASS += 1; print(f"    PASS  {label}")
    else: FAILED += 1; print(f"    FAIL  {label}")

print(__doc__)

# ---- 1. MADE's masks ---------------------------------------------
print("="*70); print("1. BUILD MADE'S MASKS"); print("="*70)
rs = np.random.default_rng(0)
D, H = 5, 8
m = rs.integers(1, D, size=H)
W1 = rs.normal(size=(H, D)); W2 = rs.normal(size=(D, H))
M1 = safe(input_mask, m, D); M2 = safe(output_mask, m, D)
print(f"  input degrees   1..{D}")
print(f"  hidden degrees  {m}\n")
if M1 is not None:
    print("  M1 (hidden x input)  -- hidden unit k may read x_j if m(k) >= j")
    print("   " + str(M1.astype(int)).replace("\n", "\n   "))
if M2 is not None:
    print("\n  M2 (output x hidden) -- output i may read unit k if i > m(k)")
    print("   " + str(M2.astype(int)).replace("\n", "\n   "))
check("M1 has the right shape", M1 is not None and M1.shape == (H, D))
check("M2 has the right shape", M2 is not None and M2.shape == (D, H))
check("output 1 reads NO hidden units (p(x1) is unconditional)",
      M2 is not None and M2[0].sum() == 0)

# ---- 2. the Jacobian ----------------------------------------------
print("\n" + "="*70); print("2. PROVE IT, BY LOOKING AT THE JACOBIAN"); print("="*70)
J = safe(jacobian, W1, M1, W2, M2) if (M1 is not None and M2 is not None) else None
if J is not None:
    print("  d(x_hat_i)/d(x_j) of the masked network:\n")
    print("   " + str(J).replace("\n", "\n   "))
    print(f"\n  max |J| on and above the diagonal   {np.abs(np.triu(J)).max():.6f}")
    print(f"  max |J| strictly below              {np.abs(np.tril(J,-1)).max():.6f}")
check("the Jacobian is strictly lower triangular",
      J is not None and safe(is_strictly_lower_triangular, J))
if J is not None:
    print("""
  STRICTLY LOWER TRIANGULAR. Output i depends on inputs j < i and on
  nothing else -- which IS the autoregressive property.

  Nothing about the forward pass changed. One pass still produces all
  D outputs, and therefore all D conditionals, at once. That is the
  whole point of masking.""")

# ---- 3. break it on purpose ----------------------------------------
print("\n" + "="*70); print("3. NOW BREAK IT: USE >= INSTEAD OF >"); print("="*70)
deg = np.arange(1, D+1)
M2bad = (deg[:, None] >= m[None, :]).astype(float)
Jbad = safe(jacobian, W1, M1, W2, M2bad) if M1 is not None else None
if Jbad is not None:
    print(f"  diagonal with the CORRECT strict >   {np.diag(J).round(4)}")
    print(f"  diagonal with the BROKEN      >=     {np.diag(Jbad).round(4)}")
check("the broken rule puts nonzero entries on the diagonal",
      Jbad is not None and np.abs(np.diag(Jbad)).max() > 1e-9)
if Jbad is not None:
    print("""
  A NONZERO DIAGONAL MEANS x_hat_i CAN SEE x_i.

  The model would predict each variable FROM ITSELF, drive the
  training loss to zero, and learn nothing at all. Its samples would
  be noise and its held-out likelihood meaningless.

  One character -- > versus >= -- is the whole difference. PixelCNN's
  mask A is the same guard wearing a different costume.""")

# ---- 4. receptive fields -------------------------------------------
print("\n" + "="*70); print("4. HOW FAR CAN A CAUSAL CONVOLUTION SEE?"); print("="*70)
k = 3
print("    layers    plain causal    dilated 1,2,4,...")
ok = True
for L in (1, 2, 4, 8, 12):
    a = safe(receptive_field_plain, L, k); b = safe(receptive_field_dilated, L, k)
    if a is None or b is None: ok = False
    print(f"    {L:>6}    {str(a):>12}    {str(b):>17}")
check("plain is 1 + L(k-1)", safe(receptive_field_plain, 8, 3) == 17)
check("dilated is 1 + (k-1)(2^L - 1)", safe(receptive_field_dilated, 8, 3) == 511)
if ok:
    import math
    Lp = math.ceil((16000-1)/(k-1)); Ld = math.ceil(math.log2((16000-1)/(k-1)+1))
    print(f"""
  TO COVER ONE SECOND OF 16 kHz AUDIO (16,000 samples):
    plain causal convolution needs   {Lp:>5} layers
    dilated causal convolution needs {Ld:>5} layers
    a factor of {Lp/Ld:.0f}

  That ratio is why WaveNet exists.""")

# ---- 5. simulate the stacks ----------------------------------------
print("\n" + "="*70); print("5. MEASURE IT, DON'T TRUST THE FORMULA"); print("="*70)
for name, dil in [("plain   (1,1,1,1)", [1,1,1,1]),
                  ("dilated (1,2,4,8)", [1,2,4,8]),
                  ("NO d=1  (2,4,8)",   [2,4,8])]:
    r = safe(reach_1d, dil, k)
    if r is None: print(f"    {name}   --"); continue
    idx = np.nonzero(r)[0]
    span = idx.max()-idx.min()+1
    holes = int((~r[idx.min():idx.max()+1]).sum())
    print(f"    {name}   reaches {r.sum():>3} inputs, span {span:>3}, holes {holes:>3}")
r1 = safe(reach_1d, [1,2,4,8], k); r2 = safe(reach_1d, [2,4,8], k)
check("the dilated stack reaches 31 inputs", r1 is not None and r1.sum() == 31)
check("...with no holes", r1 is not None and
      int((~r1[np.nonzero(r1)[0].min():np.nonzero(r1)[0].max()+1]).sum()) == 0)
check("dropping the d=1 layer puts holes in the span",
      r2 is not None and
      int((~r2[np.nonzero(r2)[0].min():np.nonzero(r2)[0].max()+1]).sum()) > 0)
if r2 is not None:
    idx = np.nonzero(r2)[0]
    print(f"""
  LOOK AT THE THIRD ROW. A (2,4,8) stack with no dilation-1 layer
  reaches {r2.sum()} inputs across a span of {idx.max()-idx.min()+1} -- leaving
  {int((~r2[idx.min():idx.max()+1]).sum())} positions INSIDE its own receptive field that it
  cannot see.

  The dilations 1,2,4,8 are the binary place values: between them
  they bridge any offset in range, exactly as the bits of a binary
  number express any integer. Remove the 1 and the odd offsets are
  unreachable.

  This is also why WaveNet uses MULTIPLE STACKS of 1,2,4,... rather
  than one very deep one.""")

# ---- 6. the masks ---------------------------------------------------
print("\n" + "="*70); print("6. PIXELCNN'S TWO MASKS"); print("="*70)
MA = safe(pixelcnn_mask, 5, 'A'); MB = safe(pixelcnn_mask, 5, 'B')
if MB is not None:
    print("  mask B (every layer after the first):")
    print("   " + str(MB.astype(int)).replace("\n", "\n   "))
if MA is not None:
    print("\n  mask A (the FIRST layer only):")
    print("   " + str(MA.astype(int)).replace("\n", "\n   "))
check("mask B keeps the centre tap", MB is not None and MB[2,2] == 1)
check("mask A zeroes the centre tap", MA is not None and MA[2,2] == 0)
check("they differ in exactly one place",
      MA is not None and MB is not None and int((MA != MB).sum()) == 1)
check("mask B zeroes everything after the centre in raster order",
      MB is not None and MB[3:].sum() == 0 and MB[2,3:].sum() == 0)
if MA is not None and MB is not None:
    print("""
  ONE TAP APART, AND THAT TAP IS THE WHOLE ARGUMENT.

  In the FIRST layer the centre tap sits directly on the pixel being
  predicted. Keeping it would let the model read the answer -- the
  same cheat as section 3's >= rule.

  In LATER layers that position no longer holds the pixel; it holds a
  summary of EARLIER pixels computed by the layer below. So mask B
  keeps it, and should: throwing it away would discard the network's
  own accumulated context.""")

# ---- 7. find the blind spot ----------------------------------------
print("\n" + "="*70); print("7. FIND THE BLIND SPOT"); print("="*70)
N = 41
print("    layers   reached   blind   future leaked")
rows = {}
for L in (1, 2, 3, 4, 5, 6):
    r = safe(single_stack_reach, L, 5, N)
    if r is None: print(f"    {L:>6}        --      --        --"); continue
    b, lk = count_blind(r, N); rows[L] = (int(r.sum()), b, lk)
    print(f"    {L:>6}   {r.sum():>7}   {b:>5}   {lk:>13}")
check("1 layer has no blind spot", rows.get(1, (0,1,0))[1] == 0)
check("the blind spot appears at 2 layers", rows.get(2, (0,0,0))[1] == 2)
check("and GROWS: 30 blind spots at 6 layers", rows.get(6, (0,0,0))[1] == 30)
check("but nothing from the future ever leaks in",
      all(v[2] == 0 for v in rows.values()) and len(rows) == 6)
if len(rows) == 6:
    print("""
  THE BLIND SPOT IS REAL, AND IT GROWS WITH DEPTH -- as L*(L-1).

  Note what is NOT wrong: the leaked column is zero everywhere, so
  the model is perfectly causal and the likelihood it computes is
  valid. The failure is the opposite. The model is blind to part of
  its OWN PAST: a wedge of pixels above and to the right, earlier in
  raster order, inside the receptive field, permanently invisible.

  Why: a mask-B kernel reaches up and left but stops at the centre on
  its own row. Stack that and the reachable set is bounded by a line
  of slope -1 rising to the right.""")

# ---- 8. close it ----------------------------------------------------
print("\n" + "="*70); print("8. CLOSE IT WITH TWO STREAMS"); print("="*70)
print("    layers   reached   blind   future leaked")
rows2 = {}
for L in (2, 4, 6, 8):
    r = safe(two_stream_reach, L, 5, N)
    if r is None: print(f"    {L:>6}        --      --        --"); continue
    b, lk = count_blind(r, N); rows2[L] = (int(r.sum()), b, lk)
    print(f"    {L:>6}   {r.sum():>7}   {b:>5}   {lk:>13}")
check("two streams have ZERO blind spots at every depth",
      len(rows2) == 4 and all(v[1] == 0 for v in rows2.values()))
check("and still leak nothing from the future",
      len(rows2) == 4 and all(v[2] == 0 for v in rows2.values()))
check("they see MORE than the single stack at 6 layers",
      6 in rows and 6 in rows2 and rows2[6][0] > rows[6][0])
a = safe(single_stack_reach, 6, 5, N); b = safe(two_stream_reach, 6, 5, N)
if a is not None and b is not None:
    cy = cx = N//2; T = causal_set(N)
    print("\n  SIDE BY SIDE AT 6 LAYERS")
    print("  X seen    . causal but BLIND    # the pixel being predicted\n")
    print("     single stack (mask B)           two streams (gated)")
    for y in range(cy-6, cy+1):
        ra = rb = ""
        for x in range(cx-8, cx+9):
            for grid, acc in ((a,'a'), (b,'b')):
                ch = "# " if (y,x)==(cy,cx) else (
                     ("X " if grid[y,x] else ". ") if T[y,x] else "  ")
                if acc == 'a': ra += ch
                else: rb += ch
        print("   " + ra + "  " + rb)
    print(f"""
  pixels the two-stream design recovers: {int((T & ~a & b).sum())}

  The VERTICAL stack covers every row strictly above, via a conv
  padded and shifted down one row. The HORIZONTAL stack covers the
  current row to the left and READS the vertical stack. The reverse
  connection is never made -- it would create a cycle and break
  causality.

  Between them they cover exactly the causal set.""")

print("\n" + "="*70)
print(f"  {PASS} passed / {FAILED} failed")
print("="*70)
if FAILED and not SOLUTION:
    print("  Fill in the TODOs above, then run again.")
    print("  Stuck? `python3 lab.py --solution` runs the worked answers.")
elif not FAILED:
    print("""  Five things worth carrying out of this hour:
    1. Masking makes TRAINING parallel. It never makes sampling
       parallel -- that is still D sequential passes.
    2. The autoregressive property is a VISIBLE fact about the
       Jacobian: strictly lower triangular, or the model cheats.
    3. One character, > versus >=, is the difference between a
       density model and a model that reads its own answer.
    4. Dilations are binary place values. Drop the 1 and the
       receptive field fills with holes.
    5. PixelCNN's blind spot is causal but invisible, grows as
       L(L-1), and takes a second stream to close.""")
