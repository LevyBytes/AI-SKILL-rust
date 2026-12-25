# Float types: `MIN_EXACT_INTEGER`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `MIN_EXACT_INTEGER`

For `f16`:

```rust
pub const MIN_EXACT_INTEGER: i16
```

For `f32`:

```rust
pub const MIN_EXACT_INTEGER: i32
```

For `f64`:

```rust
pub const MIN_EXACT_INTEGER: i64
```

For `f128`:

```rust
pub const MIN_EXACT_INTEGER: i128
```

For all these types:

`impl f64`. Nightly-only: `float_exact_integer_constants`.

Minimum integer that can be represented exactly in an [`f64`](../INDEX.md) value,
with no other integer converting to the same floating point value.

For `f16`:

For an integer `x` which satisfies `MIN_EXACT_INTEGER <= x <= MAX_EXACT_INTEGER`,
there is a "one-to-one" mapping between [`i16`](../../integer-types/signed-types.md) and [`f16`](../INDEX.md) values.
`MAX_EXACT_INTEGER + 1` also converts losslessly to [`f16`](../INDEX.md) and back to
[`i16`](../../integer-types/signed-types.md), but `MAX_EXACT_INTEGER + 2` converts to the same [`f16`](../INDEX.md) value
(and back to `MAX_EXACT_INTEGER + 1` as an integer) so there is not a
"one-to-one" mapping.

For `f32`:

For an integer `x` which satisfies `MIN_EXACT_INTEGER <= x <= MAX_EXACT_INTEGER`,
there is a "one-to-one" mapping between [`i32`](../../integer-types/signed-types.md) and [`f32`](../INDEX.md) values.
`MAX_EXACT_INTEGER + 1` also converts losslessly to [`f32`](../INDEX.md) and back to
[`i32`](../../integer-types/signed-types.md), but `MAX_EXACT_INTEGER + 2` converts to the same [`f32`](../INDEX.md) value
(and back to `MAX_EXACT_INTEGER + 1` as an integer) so there is not a
"one-to-one" mapping.

For `f64`:

For an integer `x` which satisfies `MIN_EXACT_INTEGER <= x <= MAX_EXACT_INTEGER`,
there is a "one-to-one" mapping between [`i64`](../../integer-types/signed-types.md) and [`f64`](../INDEX.md) values.
`MAX_EXACT_INTEGER + 1` also converts losslessly to [`f64`](../INDEX.md) and back to
[`i64`](../../integer-types/signed-types.md), but `MAX_EXACT_INTEGER + 2` converts to the same [`f64`](../INDEX.md) value
(and back to `MAX_EXACT_INTEGER + 1` as an integer) so there is not a
"one-to-one" mapping.

For `f128`:

For an integer `x` which satisfies `MIN_EXACT_INTEGER <= x <= MAX_EXACT_INTEGER`,
there is a "one-to-one" mapping between [`i128`](../../integer-types/c-abi-compatibility.md) and [`f128`](../INDEX.md) values.
`MAX_EXACT_INTEGER + 1` also converts losslessly to [`f128`](../INDEX.md) and back to
[`i128`](../../integer-types/c-abi-compatibility.md), but `MAX_EXACT_INTEGER + 2` converts to the same [`f128`](../INDEX.md) value
(and back to `MAX_EXACT_INTEGER + 1` as an integer) so there is not a
"one-to-one" mapping.

For all these types:

This constant is equivalent to `-MAX_EXACT_INTEGER`.

For `f64`:

```rust
#![feature(float_exact_integer_constants)]
# // FIXME(#152635): Float rounding on `i586` does not adhere to IEEE 754
# #[cfg(not(all(target_arch = "x86", not(target_feature = "sse"))))] {
let min_exact_int = f64::MIN_EXACT_INTEGER;
assert_eq!(min_exact_int, min_exact_int as f64 as i64);
assert_eq!(min_exact_int - 1, (min_exact_int - 1) as f64 as i64);
assert_ne!(min_exact_int - 2, (min_exact_int - 2) as f64 as i64);

// Below `f64::MIN_EXACT_INTEGER`, multiple integers can map to one float value
assert_eq!((min_exact_int - 1) as f64, (min_exact_int - 2) as f64);
# }
```

Examples for [`f16`, `f32` and `f128`](min-exact-integer-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L303), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L551), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L550), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L309).
