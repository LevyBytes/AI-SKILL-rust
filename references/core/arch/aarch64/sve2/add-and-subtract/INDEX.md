# SVE2: accumulating, pairwise, carrying and complex addition

- Open when SVE2 code adds each pair of neighboring lanes, for `f32`, `f64` and `s8` to `s64` elements. [SVE2: pairwise addition with `svaddp` on `f32`, `f64` and `s8` to `s64`](svaddp-floats-and-signed.md).
- Open when SVE2 code adds each pair of neighboring lanes, for `u8` to `u64` elements. [SVE2: pairwise addition with `svaddp` on `u8` to `u64`](svaddp-unsigned.md).
- Open when SVE2 code sums absolute differences into a running vector of the same width, for `s8` to `s64` and `u8` to `u64` elements. [SVE2: absolute difference and accumulate with `svaba` on `s8` to `s64` and `u8` to `u64`](svaba.md).
- Open when SVE2 code adds multiword integers and hands the carry between the bottom and top elements. [SVE2: long addition with carry with `svadclb` and `svadclt`](svadclb-svadclt.md).
- Open when SVE2 code subtracts multiword integers and hands the borrow between the bottom and top elements. [SVE2: long subtraction with borrow with `svsbclb` and `svsbclt`](svsbclb-svsbclt.md).
- Open when SVE2 code adds complex integers stored as pairs with a rotation, wrapping or saturating on overflow. [SVE2: complex integer addition with `svcadd` and `svqcadd`](svcadd-svqcadd.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
