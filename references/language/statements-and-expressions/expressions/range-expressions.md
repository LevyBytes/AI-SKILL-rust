# Range expressions

r[expr.range]

r[expr.range.syntax]

```grammar,expressions
RangeExpression ->
      RangeExpr
    | RangeFromExpr
    | RangeToExpr
    | RangeFullExpr
    | RangeInclusiveExpr
    | RangeToInclusiveExpr

RangeExpr -> Expression `..` Expression

RangeFromExpr -> Expression `..`

RangeToExpr -> `..` Expression

RangeFullExpr -> `..`

RangeInclusiveExpr -> Expression `..=` Expression

RangeToInclusiveExpr -> `..=` Expression
```

r[expr.range.behavior]
The `..` and `..=` operators will construct an object of one of the `std::ops::Range` (or `core::ops::Range`) variants, according to the following table:

| Production             | Syntax        | Type                         | Range                 |
|------------------------|---------------|------------------------------|-----------------------|
| RangeExpr            | start`..`end  | [std::ops::Range](../../../core/ops/ranges/range-struct/range-struct.md)            | start &le; x &lt; end |
| RangeFromExpr        | start`..`     | [std::ops::RangeFrom](../../../core/ops/ranges/range-from-struct/range-from-struct.md)        | start &le; x          |
| RangeToExpr          | `..`end       | [std::ops::RangeTo](../../../core/ops/ranges/range-to-struct/range-to-struct.md)          |            x &lt; end |
| RangeFullExpr        | `..`          | [std::ops::RangeFull](../../../core/ops/ranges/range-full-struct/range-full-struct.md)        |            -          |
| RangeInclusiveExpr   | start`..=`end | [std::ops::RangeInclusive](../../../core/ops/ranges/range-inclusive-struct/range-inclusive-struct.md)   | start &le; x &le; end |
| RangeToInclusiveExpr | `..=`end      | [std::ops::RangeToInclusive](../../../core/ops/ranges/range-toinclusive-struct/range-toinclusive-struct.md) |            x &le; end |

Examples:

```rust
1..2;   // std::ops::Range
3..;    // std::ops::RangeFrom
..4;    // std::ops::RangeTo
..;     // std::ops::RangeFull
5..=6;  // std::ops::RangeInclusive
..=7;   // std::ops::RangeToInclusive
```

r[expr.range.equivalence]
The following expressions are equivalent.

```rust
let x = std::ops::Range {start: 0, end: 10};
let y = 0..10;

assert_eq!(x, y);
```

r[expr.range.for]
Ranges can be used in `for` loops:

```rust
for i in 1..11 {
    println!("{}", i);
}
```

Source: [`range-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/range-expr.html).
