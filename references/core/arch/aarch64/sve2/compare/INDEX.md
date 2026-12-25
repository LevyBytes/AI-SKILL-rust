# SVE2: matching, histograms and pairwise minimum or maximum

- Open when SVE2 code marks the 8 or 16-bit lanes that equal any value of a second vector, or none of them. [SVE2: detecting matching elements with `svmatch` and `svnmatch`](svmatch-svnmatch.md).
- Open when SVE2 code must know how often each value occurs in a second vector or within its 128-bit segment. [SVE2: histogram counts with `svhistcnt` and `svhistseg`](svhistcnt-svhistseg.md).
- Open when SVE2 code keeps the larger lane of each neighboring pair, for `f32`, `f64` and `s8` to `s64` elements. [SVE2: pairwise maximum with `svmaxp` on `f32`, `f64` and `s8` to `s64`](svmaxp-floats-and-signed.md).
- Open when SVE2 code keeps the larger lane of each neighboring pair, for `u8` to `u64` elements. [SVE2: pairwise maximum with `svmaxp` on `u8` to `u64`](svmaxp-unsigned.md).
- Open when SVE2 code keeps the smaller lane of each neighboring pair, for `f32`, `f64` and `s8` to `s64` elements. [SVE2: pairwise minimum with `svminp` on `f32`, `f64` and `s8` to `s64`](svminp-floats-and-signed.md).
- Open when SVE2 code keeps the smaller lane of each neighboring pair, for `u8` to `u64` elements. [SVE2: pairwise minimum with `svminp` on `u8` to `u64`](svminp-unsigned.md).
- Open when SVE2 code reduces neighboring `f32` or `f64` lanes to their extreme by the number rule. [SVE2: pairwise maximum and minimum number with `svmaxnmp` and `svminnmp`](svmaxnmp-svminnmp.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
