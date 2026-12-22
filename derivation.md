# Noninterlacing Ehrhart Numerators of Prism Slices

## Statement and scope

Luis Ferroni and Daniel McGinnis, [Lattice points in slices of prisms](https://doi.org/10.4153/S0008414X24000233), *Canadian Journal of Mathematics* 77(3) (2025), 1013–1040. The target is §5.3, Conjecture 5.12, [journal p.1034](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BD4DAAE19B3FBECB840B658A189198ED/S0008414X24000233a.pdf/lattice_points_in_slices_of_prisms.pdf#page=22), also [arXiv:2202.11808v2, p.20](https://arxiv.org/pdf/2202.11808v2#page=20). The slice and its dimension appear in §1 and §2.1, and the definition of $h^*$ opens §5.

For $\mathbf c=(c_1,\ldots,c_n)\in\mathbb Z_{>0}^n$ the thin slice is
$$
P(\mathbf c,k)=\{y\in\mathbb R^n:0\le y_i\le c_i,\ \sum_i y_i=k\}.
$$
Take the paper's positive integral parameter $k$. Conjecture 5.12 first predicts real-rootedness of the Ehrhart numerator $h^*(P(\mathbf c,k),x)$. Its second claim, using the paper's notation, is

> Moreover, if $c_n\ge2$, define $\mathbf c'=(c_1,\ldots,c_{n-1},c_n-1,1)\in\mathbb Z^{n+1}_{>0}$, then the roots of $h^*(\mathscr R_{k,\mathbf c},x)$ and $h^*(\mathscr R_{k,\mathbf c'},x)$ interlace.

A single admissible pair with failure of alternation refutes this second claim. The construction uses only $0<k<\sum_i c_i$. Each slice then has dimension $n-1$, since the hyperplane meets the open box. Its vertices have all but at most one coordinate at an integral endpoint, so all vertices are integral. Relative interior is given by strict inequalities in the box. This avoids any convention about empty slices or collapsed slices.

## An infinite family

For each integer $r\ge6$, let
$$
 k=r+1,\qquad
 \mathbf c=(\underbrace{1,\dots,1}_{2r},2),\qquad
 \mathbf c'=(\underbrace{1,\dots,1}_{2r+2}).
$$
Write $A=h^*(P(\mathbf c,k),x)$ and $B=h^*(P(\mathbf c',k),x)$. Their dimensions are $2r$ and $2r+1$ respectively, and both slices have total capacity $2r+2$. Up to permuting coordinates, this is the last split in the chain the authors display immediately after the conjecture.

### Reading the leading coefficients from interior counts

For either slice, use $n$ for its own number of coordinates and $d=n-1$ for its dimension. Let $E(t)$ count lattice points in $tP$ and $I(t)$ those in the relative interior for $t\ge1$. Write
$$
 \sum_{t\ge0}E(t)x^t=\frac{H(x)}{(1-x)^n},\qquad H(x)=\sum_{j=0}^d h_jx^j.
$$
The two binomial expansions needed below are
$$
 E(t)=\sum_{j=0}^d h_j\binom{t+d-j}{d},\qquad
 I(t)=\sum_{j=0}^d h_j\binom{t+j-1}{d}.
$$
The first comes from the series. The second is Ehrhart–Macdonald reciprocity applied to the first. For completeness, the following direct argument proves both in this setting.

For $S\subseteq[n]$, put $s=|S|$ and $c_S=\sum_{i\in S}c_i$. Inclusion–exclusion on upper bounds in the weak composition of $kt$ gives
$$
 E(t)=\sum_{c_S<k}(-1)^s\binom{(k-c_S)t+d-s}{d}.
$$
Every contributing $S$ is proper. For $t\ge0$ the top index is nonnegative, and a top index less than $d$ gives zero. This makes $E$ a polynomial of degree at most $d$, so the coefficients of $H$ from degree $d+1$ onward vanish by finite differences. Replacing $t$ by $-t$ in the polynomial identity, and using $\binom{-u}{d}=(-1)^d\binom{u+d-1}{d}$, gives
$$
 (-1)^dE(-t)=\sum_{c_S<k}(-1)^s\binom{(k-c_S)t+s-1}{d}.
$$
To count interior points directly, subtract 1 from each coordinate. The new coordinates are nonnegative, sum to $kt-n$, and must be less than $c_i t-1$. Subtracting the forbidden thresholds for indices in $S$ leaves sum $(k-c_S)t-n+s$. This is negative for $c_S\ge k$ because either $s<n$ or $c_S=\sum_i c_i>k$. For $c_S<k$ the corresponding binomial has exactly the top index in the last display, nonnegative for $t\ge1$. Thus the display counts $I(t)$. The same negative-binomial identity applied to the first expansion gives the second.

Both slices have $I(1)=0$ due to their unit coordinates. At dilation 2 all unit coordinates are forced to 1, and the exceptional coordinate of $A$ is forced to 2, so $I(2)=1$ for each slice. Consequently,
$$
 h_d=0,\qquad h_{d-1}=1,\qquad h_{d-2}=I(3)-n.
$$
In particular $A$ and $B$ are monic of degrees $2r-1$ and $2r$.

At dilation 3 each unit coordinate is 1 or 2. For $A$, if the exceptional coordinate equals $z\in\{1,2,3,4,5\}$, then $r+3-z$ of the other coordinates must be 2. For $B$, exactly $r+1$ coordinates must be 2. Hence the coefficients just below the leading terms are
$$
 a=[x^{2r-2}]A=\sum_{j=r-2}^{r+2}\binom{2r}{j}-(2r+1),\qquad
 b=[x^{2r-1}]B=\binom{2r+2}{r+1}-(2r+2).
$$
Pascal's identity gives
$$
 a-b=2\binom{2r}{r-2}-\binom{2r}{r}+1
 =\binom{2r}{r}\frac{r^2-5r-2}{(r+1)(r+2)}+1>0
 \quad(r\ge6).
$$

### Why this obstructs interlacing

Both numerator polynomials have constant term 1 and nonnegative coefficients by the source's Theorem 1.7. Thus any real root is strictly negative. Even weak interlacing, with roots repeated according to multiplicity, would require
$$
 \beta_1\le\alpha_1\le\beta_2\le\cdots\le\alpha_{2r-1}\le\beta_{2r}<0,
$$
where $\alpha_i$ are roots of $A$ and $\beta_i$ are roots of $B$. By Vieta,
$$
 a=-\sum_{i=1}^{2r-1}\alpha_i
 \le-\sum_{i=1}^{2r-1}\beta_i=b+\beta_{2r}<b.
$$
This contradicts $a>b$. The argument concerns the interlacing assertion only.

## A concrete pair with simple real roots

For $r=6$, take $k=7$, twelve ones and a 2, then fourteen ones. The dilation-3 interior counts are $3498$ and $3432$. After subtracting 13 and 14, the two subleading coefficients are **3485 and 3418**. The coefficient lists in increasing degree are
$$
\begin{split}
A:\ &1,2495,296971,6482789,43248752,108646446,\\
    &111564662,46923980,7484385,370605,3485,1,\\
B:\ &1,3418,568270,16972890,155600485,549831736,\\
    &829218404,549831736,155600485,16972890,568270,3418,1.
\end{split}
$$
The entries can be recovered from
$$
 E(t)=[z^{kt}]\prod_{i=1}^n(1+z+\cdots+z^{tc_i}),\qquad
 h_j=\sum_{i=0}^j(-1)^i\binom ni E(j-i).
$$
As an extra check, at the following increasing inputs each row has alternating signs ending positive. The first sign is the limiting sign at negative infinity.
$$
\begin{array}{c|l}
A&-\infty,-3000,-80,-10,-5,-2,-9/10,-2/5,-1/10,-3/50,-1/100,0\\
B&-\infty,-3000,-100,-20,-7,-2,-1,-7/10,-3/10,-1/10,-1/25,-7/1000,0
\end{array}
$$
There are as many disjoint sign changes as the respective degrees. Every root is therefore simple, real and negative. The endpoint 0 uses $H(0)=1$. Thus the obstruction persists for polynomials that individually satisfy the first clause of Conjecture 5.12.

## The earlier, smaller witness

The search first flagged $r=5$, $k=6$, with capacities ten ones followed by 2, then twelve ones. The subleading test is inconclusive here. In increasing degree the coefficients are
$$
\begin{split}
 A:\ &1,661,31846,312146,927706,960774,347986,38686,901,1,\\
 B:\ &1,912,62767,878932,3834832,6169360,3834832,878932,62767,912,1.
\end{split}
$$
The sum of the leading three terms of $A(-850)$ is $850^7(51\cdot850-38686)>0$, and each remaining pair, starting from degree 6, and the constant are positive in aggregate. Thus $A$ has a root below $-850$. For $t\ge850$, the first four terms of $B(-t)$ sum to
$$
 t^8\bigl[t(t-912)+62767-878932/t\bigr]>0,
$$
since the bracket is increasing there and positive at 850. The remaining terms pair positively from degree 6 downward, with positive constant. So $B$ has no root at or below $-850$. This also rules out weak interlacing.


