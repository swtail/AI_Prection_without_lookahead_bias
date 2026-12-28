# 1. Introduction

This paragraph is filler text used to check justified setting, line spacing and the first-line indent. It carries no claims. This paragraph is filler text used to check justified setting, line spacing and the first-line indent. It carries no claims. This paragraph is filler text used to check justified setting, line spacing and the first-line indent. It carries no claims. 

This paragraph is filler text used to check justified setting, line spacing and the first-line indent. It carries no claims. This paragraph is filler text used to check justified setting, line spacing and the first-line indent. It carries no claims. This paragraph is filler text used to check justified setting, line spacing and the first-line indent. It carries no claims.  Inline code such as `binary_search(a, x)` stays in monospace, and inline maths such as $O(n \log n)$ is a real equation.

## 1.1 A Level-Two Heading

This paragraph is filler text used to check justified setting, line spacing and the first-line indent. It carries no claims. This paragraph is filler text used to check justified setting, line spacing and the first-line indent. It carries no claims. 

### 1.1.1 A level-three heading

This paragraph is filler text used to check justified setting, line spacing and the first-line indent. It carries no claims. This paragraph is filler text used to check justified setting, line spacing and the first-line indent. It carries no claims. 

# 2. Methods

The loss is defined in Equation 1.

$$\mathcal{L}(\theta) = -\frac{1}{N}\sum_{i=1}^{N}\left[y_i \log \hat{y}_i + (1-y_i)\log(1-\hat{y}_i)\right] \tag{1}$$

The softmax and the attention matrix follow.

$$\mathrm{softmax}(z)_j = \frac{e^{z_j}}{\sum_{k=1}^{K} e^{z_k}} \tag{2}$$

$$A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}, \qquad \lVert x \rVert_2 = \sqrt{\sum_{i} x_i^2} \tag{3}$$

$$f(x) = \begin{cases} 1 & \text{if } x \in \mathbb{R}^{+} \\ 0 & \text{otherwise} \end{cases}, \qquad \mathrm{F}_1 = \frac{2PR}{P+R}, \qquad S = \left\{ x : |x| \le 1 \right\} \tag{4}$$

$$T(n) = 2T\left(\frac{n}{2}\right) + \Theta(n), \quad \arg\max_{\theta} \; P(D \mid \theta), \quad \lfloor n/2 \rfloor, \quad \int_0^1 x^2 \, dx \tag{5}$$

::: {.table}
| Stage | Description | *n* | Score |
|---|---|---|---|
| 1\. Awareness | Cells that begin with a number and a full stop must not turn into lists | 1 | 1.00 |
| 2\. Practice | A second row of filler text in the long column | 2 | 2.00\* |
| Section row | | | |
| 3\. Mastery | Third row | 3 | 3.00\*\* |

Table: Table 1. Short Table With a Note

\**p* < .05. \*\**p* < .01. Filler markers only.
:::

This paragraph is filler text used to check justified setting, line spacing and the first-line indent. It carries no claims. This paragraph is filler text used to check justified setting, line spacing and the first-line indent. It carries no claims. 

``` {.python caption="Listing 1. Binary search over a sorted list; `hi` is exclusive."}
def binary_search(a, x):
    """Return an index of x in sorted list a, or -1."""
    lo, hi = 0, len(a)

    while lo < hi:
        mid = (lo + hi) // 2      # integer midpoint
        if a[mid] == x:
            return mid
        elif a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return -1  # "quotes", -- dashes and ... stay exactly as typed
```

``` {.text caption="Listing 2. A 100-column line shrinks instead of wrapping."}
for each node v in G do  if dist[v] > dist[u] + w(u, v) then  dist[v] <- dist[u] + w(u, v)  end  end
    prev[v] <- u
```

![Figure 1. A placeholder figure, used to check width, centring and the caption style.](fig1.png)

# 3. Results

> "This is how a quotation from a participant is set, with a thin gold rule on the left."

- First bullet of filler text.
- Second bullet of filler text.
    - A nested bullet.

1. First numbered point.
2. Second numbered point.

::: {.table}
| No. | Name | Description | Value |
|---|---|---|---|
| 1 | Item 1 | A longer description column that should be left aligned and may wrap onto a second line, row 1 | 1.00 |
| 2 | Item 2 | A longer description column that should be left aligned and may wrap onto a second line, row 2 | 2.00 |
| 3 | Item 3 | A longer description column that should be left aligned and may wrap onto a second line, row 3 | 3.00 |
| 4 | Item 4 | A longer description column that should be left aligned and may wrap onto a second line, row 4 | 4.00 |
| 5 | Item 5 | A longer description column that should be left aligned and may wrap onto a second line, row 5 | 5.00 |
| 6 | Item 6 | A longer description column that should be left aligned and may wrap onto a second line, row 6 | 6.00 |
| 7 | Item 7 | A longer description column that should be left aligned and may wrap onto a second line, row 7 | 7.00 |
| 8 | Item 8 | A longer description column that should be left aligned and may wrap onto a second line, row 8 | 8.00 |
| 9 | Item 9 | A longer description column that should be left aligned and may wrap onto a second line, row 9 | 9.00 |
| 10 | Item 10 | A longer description column that should be left aligned and may wrap onto a second line, row 10 | 10.00 |
| 11 | Item 11 | A longer description column that should be left aligned and may wrap onto a second line, row 11 | 11.00 |
| 12 | Item 12 | A longer description column that should be left aligned and may wrap onto a second line, row 12 | 12.00 |
| 13 | Item 13 | A longer description column that should be left aligned and may wrap onto a second line, row 13 | 13.00 |
| 14 | Item 14 | A longer description column that should be left aligned and may wrap onto a second line, row 14 | 14.00 |
| 15 | Item 15 | A longer description column that should be left aligned and may wrap onto a second line, row 15 | 15.00 |
| 16 | Item 16 | A longer description column that should be left aligned and may wrap onto a second line, row 16 | 16.00 |
| 17 | Item 17 | A longer description column that should be left aligned and may wrap onto a second line, row 17 | 17.00 |
| 18 | Item 18 | A longer description column that should be left aligned and may wrap onto a second line, row 18 | 18.00 |
| 19 | Item 19 | A longer description column that should be left aligned and may wrap onto a second line, row 19 | 19.00 |
| 20 | Item 20 | A longer description column that should be left aligned and may wrap onto a second line, row 20 | 20.00 |
| 21 | Item 21 | A longer description column that should be left aligned and may wrap onto a second line, row 21 | 21.00 |
| 22 | Item 22 | A longer description column that should be left aligned and may wrap onto a second line, row 22 | 22.00 |
| 23 | Item 23 | A longer description column that should be left aligned and may wrap onto a second line, row 23 | 23.00 |
| 24 | Item 24 | A longer description column that should be left aligned and may wrap onto a second line, row 24 | 24.00 |
| 25 | Item 25 | A longer description column that should be left aligned and may wrap onto a second line, row 25 | 25.00 |
| 26 | Item 26 | A longer description column that should be left aligned and may wrap onto a second line, row 26 | 26.00 |
| 27 | Item 27 | A longer description column that should be left aligned and may wrap onto a second line, row 27 | 27.00 |
| 28 | Item 28 | A longer description column that should be left aligned and may wrap onto a second line, row 28 | 28.00 |
| 29 | Item 29 | A longer description column that should be left aligned and may wrap onto a second line, row 29 | 29.00 |
| 30 | Item 30 | A longer description column that should be left aligned and may wrap onto a second line, row 30 | 30.00 |

Table: Table 2. Long Table That May Break Across Pages

The header row should repeat on each new page and this note should stay with the last rows.
:::

# References

Placeholder, A. (n.d.). *Filler reference used to check the hanging indent of the reference list, long enough to run on to a second line of text*. Not a real source.

Placeholder, B. (n.d.). *Second filler reference*. Not a real source.

# Appendix A. Survey Items

::: {.survey}
1. This is a survey item with a hanging indent, written long enough that it wraps on to a second line so the indent can be checked properly.
2. This is a second item.
:::

# Appendix B. Transcript

::: {.transcript}
**Interviewer:** A line of filler transcript text.

**Participant:** Another line of filler transcript text, long enough to wrap on to a second line so that the compact style and its hanging indent can both be checked.
:::
