# SSE3 intrinsics

- Open when neighbouring lanes need opposite operations in one step, such as interleaved real and imaginary parts. [SSE3: alternating add and subtract with `_mm_addsub_ps` and `_mm_addsub_pd`](addsub-ps-and-addsub-pd.md).
- Open when adjacent lanes of the same vector are added or subtracted, as in reducing a vector to one sum. [SSE3: horizontal float arithmetic with `_mm_hadd_ps`, `_mm_hadd_pd`, `_mm_hsub_ps` and `_mm_hsub_pd`](hadd-and-hsub-ps-and-pd.md).
- Open when the low double, or every even or odd float, must appear twice. [SSE3: duplicating lanes with `_mm_movedup_pd`, `_mm_loaddup_pd`, `_mm_movehdup_ps` and `_mm_moveldup_ps`](movedup-loaddup-movehdup-and-moveldup.md).
- Open when a 128-bit read may cross a cache line, as an alternative to `_mm_loadu_si128`. [SSE3: unaligned integer load with `_mm_lddqu_si128`](lddqu-si128.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
