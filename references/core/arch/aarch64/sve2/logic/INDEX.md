# SVE2: bitwise select and exclusive OR

- Open when SVE2 code takes each bit from the first or second vector by a mask, for `s8` to `s64` and `u8` to `u64` elements. [SVE2: bitwise select with `svbsl` on `s8` to `s64` and `u8` to `u64`](svbsl.md).
- Open when SVE2 code blends the inverse of the first vector with the second by a mask, for `s8` to `s64` and `u8` to `u64` elements. [SVE2: bitwise select, first input inverted, with `svbsl1n` on `s8` to `s64` and `u8` to `u64`](svbsl1n.md).
- Open when SVE2 code blends the first vector with the inverse of the second by a mask, for `s8` to `s64` and `u8` to `u64` elements. [SVE2: bitwise select, second input inverted, with `svbsl2n` on `s8` to `s64` and `u8` to `u64`](svbsl2n.md).
- Open when SVE2 code blends two vectors by a mask and flips the result, for `s8` to `s64` and `u8` to `u64` elements. [SVE2: inverted bitwise select with `svnbsl` on `s8` to `s64` and `u8` to `u64`](svnbsl.md).
- Open when SVE2 code combines three inputs in one step, for `s8` to `s64` and `u8` to `u64` elements. [SVE2: exclusive OR of three vectors with `sveor3` on `s8` to `s64` and `u8` to `u64`](sveor3.md).
- Open when SVE2 code clears bits of the second vector by the third and toggles the first with the result, for `s8` to `s64` and `u8` to `u64` elements. [SVE2: bit clear and exclusive OR with `svbcax` on `s8` to `s64` and `u8` to `u64`](svbcax.md).
- Open when SVE2 code mixes two vectors and rotates each lane by an immediate count. [SVE2: exclusive OR and rotate right with `svxar`](svxar.md).
- Open when SVE2 code combines the even elements of one vector with the odd elements of another, for `s8` to `s64` and `u8` to `u64` elements. [SVE2: interleaving exclusive OR, bottom with top, with `sveorbt` on `s8` to `s64` and `u8` to `u64`](sveorbt.md).
- Open when SVE2 code combines the odd elements of one vector with the even elements of another, for `s8` to `s64` and `u8` to `u64` elements. [SVE2: interleaving exclusive OR, top with bottom, with `sveortb` on `s8` to `s64` and `u8` to `u64`](sveortb.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
