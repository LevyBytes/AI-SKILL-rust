# Hexagon scalar: `sf` and `df` floating-point arithmetic and comparison

- Open when loading an `f32` or `f64` constant from a 10-bit immediate, in its positive or negative form. [Hexagon scalar: floating-point constants with `sfmake` and `dfmake`](sfmake-and-dfmake.md).
- Open when summing or subtracting two `f32` values. [Hexagon scalar: single-precision `sfadd` and `sfsub`](sfadd-and-sfsub.md).
- Open when summing or subtracting two `f64` values on V66 or later. [Hexagon scalar: double-precision `dfadd` and `dfsub`](dfadd-and-dfsub.md).
- Open when multiplying `f32` values, adding the product to or subtracting it from a register, or using the `lib` and `scale` forms. [Hexagon scalar: single-precision multiply, multiply-add and multiply-subtract with `sfmpy`, `sfmpyacc` and `sfmpynac`](sfmpy-sfmpyacc-and-sfmpynac.md).
- Open when an `f64` product is assembled on V67 or later from its `ll`, `lh` and `hh` steps, the last two adding into a register pair. [Hexagon scalar: double-precision multiply steps with `dfmpyfix`, `dfmpyll`, `dfmpylhacc` and `dfmpyhhacc`](dfmpyfix-dfmpyll-dfmpylhacc-and-dfmpyhhacc.md).
- Open when `f32` code calls a fixup step, which takes two operands in the `n` and `d` forms and one in the `r` form. [Hexagon scalar: single-precision fixups with `sffixupn`, `sffixupd` and `sffixupr`](sffixupn-sffixupd-and-sffixupr.md).
- Open when testing two `f32` values for equal, greater, greater or equal, or unordered into a predicate. [Hexagon scalar: single-precision comparisons with `sfcmp_eq`, `sfcmp_gt`, `sfcmp_ge` and `sfcmp_uo`](sfcmp-eq-gt-ge-and-uo.md).
- Open when testing two `f64` values for equal, greater, greater or equal, or unordered into a predicate. [Hexagon scalar: double-precision comparisons with `dfcmp_eq`, `dfcmp_gt`, `dfcmp_ge` and `dfcmp_uo`](dfcmp-eq-gt-ge-and-uo.md).
- Open when checking an `f32` or `f64` against the classes that a 5-bit immediate selects, with the answer in a predicate. [Hexagon scalar: classifying values with `sfclass` and `dfclass`](sfclass-and-dfclass.md).
- Open when picking the larger or smaller of two `f32` values, or of two `f64` values on V67 or later. [Hexagon scalar: floating-point minimum and maximum with `sfmax`, `sfmin`, `dfmax` and `dfmin`](sfmax-sfmin-dfmax-and-dfmin.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
