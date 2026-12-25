# Integer literal expressions

r[expr.literal.int]

r[expr.literal.int.intro]
An integer literal expression consists of a single [INTEGER_LITERAL](../../../lexical-structure/literals/integer-literals.md) token.

r[expr.literal.int.suffix]
If the token has a [suffix](../../../lexical-structure/literals/character-and-string-forms.md), the suffix must be the name of one of the [primitive integer types](../../../type-system/types/numeric-types.md): `u8`, `i8`, `u16`, `i16`, `u32`, `i32`, `u64`, `i64`, `u128`, `i128`, `usize`, or `isize`, and the expression has that type.

r[expr.literal.int.infer]
If the token has no suffix, the expression's type is determined by type inference:

r[expr.literal.int.inference-unique-type]

* If an integer type can be _uniquely_ determined from the surrounding program context, the expression has that type.

r[expr.literal.int.inference-default]

* If the program context under-constrains the type, it defaults to the signed 32-bit integer `i32`.

r[expr.literal.int.inference-error]

* If the program context over-constrains the type, it is considered a static type error.

Examples of integer literal expressions:

```rust
123;                               // type i32
123i32;                            // type i32
123u32;                            // type u32
123_u32;                           // type u32
let a: u64 = 123;                  // type u64

0xff;                              // type i32
0xff_u8;                           // type u8

0o70;                              // type i32
0o70_i16;                          // type i16

0b1111_1111_1001_0000;             // type i32
0b1111_1111_1001_0000i64;          // type i64

0usize;                            // type usize
```

r[expr.literal.int.representation]
The value of the expression is determined from the string representation of the token as follows:

r[expr.literal.int.radix]

* An integer radix is chosen by inspecting the first two characters of the string, as follows:

    * `0b` indicates radix 2
    * `0o` indicates radix 8
    * `0x` indicates radix 16
    * otherwise the radix is 10.

r[expr.literal.int.radix-prefix-stripped]

* If the radix is not 10, the first two characters are removed from the string.

r[expr.literal.int.type-suffix-stripped]

* Any suffix is removed from the string.

r[expr.literal.int.separators-stripped]

* Any underscores are removed from the string.

r[expr.literal.int.u128-value]

* The string is converted to a `u128` value as if by [`u128::from_str_radix`](../../../../core/primitive-types/integer-types/parsing-and-formatting/from-str-radix.md#from_str_radix) with the chosen radix. If the value does not fit in `u128`, it is a compiler error.

r[expr.literal.int.cast]

* The `u128` value is converted to the expression's type via a [numeric cast](../operator-expressions/casts/numeric-casts-between-integers-and-from-floats.md).

> [!NOTE]
> The final cast will truncate the value of the literal if it does not fit in the expression's type. `rustc` includes a [lint check](../../../attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes) named `overflowing_literals`, defaulting to `deny`, which rejects expressions where this occurs.

> [!NOTE]
> `-1i8`, for example, is an application of the [negation operator](../operator-expressions/negation-operators.md) to the literal expression `1i8`, not a single integer literal expression. See [Overflow](../operator-expressions/overflow.md#overflow) for notes on representing the most negative value for a signed type.

Source: [`literal-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/literal-expr.html#integer-literal-expressions).
