# SVE2: widening and narrowing conversions

- Open when SVE2 code sign-extends or zero-extends every even-numbered or odd-numbered integer element. [SVE2: widening bottom and top elements with `svmovlb` and `svmovlt`](svmovlb-svmovlt.md).
- Open when SVE2 code packs integer lanes into half the width with the same sign and clamps values that do not fit. [SVE2: saturating narrowing with `svqxtnb` and `svqxtnt`](svqxtnb-svqxtnt.md).
- Open when SVE2 code packs signed results into unsigned bytes, halfwords or words. [SVE2: saturating narrowing from signed to unsigned with `svqxtunb` and `svqxtunt`](svqxtunb-svqxtunt.md).
- Open when SVE2 code widens the odd-numbered `f32` elements, or narrows `f64` lanes into them, next to a plain `svcvt`. [SVE2: converting top elements between `f32` and `f64` with `svcvtlt` and `svcvtnt`](svcvtlt-svcvtnt.md).
- Open when SVE2 code wants odd rounding when it narrows into the bottom or top elements. [SVE2: narrowing `f64` to `f32` with rounding to odd, `svcvtx` and `svcvtxnt`](svcvtx-svcvtxnt.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
