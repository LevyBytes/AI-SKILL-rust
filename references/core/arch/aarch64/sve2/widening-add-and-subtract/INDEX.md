# SVE2: widening addition and subtraction

- Open when SVE2 code adds the even-numbered narrow elements of two operands without overflow. [SVE2: long addition of bottom elements with `svaddlb`](svaddlb.md).
- Open when SVE2 code adds the odd-numbered narrow elements of two operands without overflow. [SVE2: long addition of top elements with `svaddlt`](svaddlt.md).
- Open when SVE2 code adds the even-numbered signed elements of one operand to the odd-numbered ones of the other. [SVE2: long addition of bottom to top elements with `svaddlbt`](svaddlbt.md).
- Open when SVE2 code adds even-numbered narrow elements to lanes that are already twice as wide. [SVE2: wide addition of bottom elements with `svaddwb`](svaddwb.md).
- Open when SVE2 code adds odd-numbered narrow elements to lanes that are already twice as wide. [SVE2: wide addition of top elements with `svaddwt`](svaddwt.md).
- Open when SVE2 code subtracts even-numbered narrow elements and keeps the full result in wider lanes. [SVE2: long subtraction of bottom elements with `svsublb`](svsublb.md).
- Open when SVE2 code subtracts odd-numbered narrow elements and keeps the full result in wider lanes. [SVE2: long subtraction of top elements with `svsublt`](svsublt.md).
- Open when SVE2 code subtracts odd-numbered signed elements from even-numbered ones, or the other way round. [SVE2: long subtraction between bottom and top elements with `svsublbt` and `svsubltb`](svsublbt-svsubltb.md).
- Open when SVE2 code takes even-numbered narrow elements away from lanes that are already twice as wide. [SVE2: wide subtraction of bottom elements with `svsubwb`](svsubwb.md).
- Open when SVE2 code takes odd-numbered narrow elements away from lanes that are already twice as wide. [SVE2: wide subtraction of top elements with `svsubwt`](svsubwt.md).
- Open when SVE2 code needs the distance between even-numbered narrow elements in lanes twice as wide. [SVE2: long absolute difference of bottom elements with `svabdlb`](svabdlb.md).
- Open when SVE2 code needs the distance between odd-numbered narrow elements in lanes twice as wide. [SVE2: long absolute difference of top elements with `svabdlt`](svabdlt.md).
- Open when SVE2 code sums distances between even-numbered narrow elements into wider running lanes. [SVE2: long absolute difference and accumulate, bottom elements, with `svabalb`](svabalb.md).
- Open when SVE2 code sums distances between odd-numbered narrow elements into wider running lanes. [SVE2: long absolute difference and accumulate, top elements, with `svabalt`](svabalt.md).
- Open when SVE2 code adds neighboring narrow lanes onto a running vector of wider lanes, for `s16` to `s64` elements. [SVE2: pairwise long addition into an accumulator with `svadalp` on `s16` to `s64`](svadalp-s16-s32-s64.md).
- Open when SVE2 code adds neighboring narrow lanes onto a running vector of wider lanes, for `u16` to `u64` elements. [SVE2: pairwise long addition into an accumulator with `svadalp` on `u16` to `u64`](svadalp-u16-u32-u64.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
