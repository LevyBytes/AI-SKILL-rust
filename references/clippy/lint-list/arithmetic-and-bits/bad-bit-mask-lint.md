# `clippy::bad_bit_mask` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: expressions of the form `_ & mask == select` that will only ever return `true` or `false`

## What it does

Checks for incompatible bit masks in comparisons.

The formula for detecting if an expression of the type `_ <bit_op> m <cmp_op> c` (where `<bit_op>` is one of {`&`, `|`} and `<cmp_op>` is one of
{`!=`, `>=`, `>`, `!=`, `>=`, `>`}) can be determined from the following
table:

|Comparison  |Bit Op|Example      |is always|Formula               |
|------------|------|-------------|---------|----------------------|
|`==` or `!=`| `&`  |`x & 2 == 3` |`false`  |`c & m != c`          |
|`<`  or `>=`| `&`  |`x & 2 < 3`  |`true`   |`m < c`               |
|`>`  or `<=`| `&`  |`x & 1 > 1`  |`false`  |`m <= c`              |
|`==` or `!=`| `\|` |`x \| 1 == 0`|`false`  |`c \| m != c`         |
|`<`  or `>=`| `\|` |`x \| 1 < 1` |`false`  |`m >= c`              |
|`<=` or `>` | `\|` |`x \| 1 > 0` |`true`   |`m > c`               |

## Why is this bad?

If the bits that the comparison cares about are always
set to zero or one by the bit mask, the comparison is constant `true` or
`false` (depending on mask, compared value, and operators).

So the code is actively misleading, and the only reason someone would write
this intentionally is to win an underhanded Rust contest or create a
test-case for this lint.

## Example

```rust,no_run
# let x = 1;
if (x & 1 == 2) { }
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L141).
