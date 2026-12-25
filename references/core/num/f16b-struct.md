# `core::num::f16b` struct

`core::num::f16b`.

```rust
#[repr(transparent)]
pub struct f16b(/* private fields */);
```

Nightly-only: `f16b`.

A 16-bit brain floating-point value.

This type stores values using the bfloat16 encoding. It deliberately
exposes only raw-bit construction, comparison, formatting, and lossless
widening to [`f32`](../primitive-types/float-types/f32-type.md).

The 16-bit brain floating-point intends to preserve the dynamic range of
a 32-bit floating-point value while using half the storage. It does
this by using 8 bits for the exponent, the same as `f32`, but only
using 7 bits for the mantissa. See [Wikipedia on bfloat16](https://en.wikipedia.org/wiki/Bfloat16_floating-point_format) for
more information.

## Trait implementations

```rust
impl Copy for f16b
impl Clone for f16b
impl Default for f16b
impl PartialEq for f16b
impl PartialOrd for f16b
impl From<f16b> for f32
impl Debug for f16b
impl LowerExp for f16b
impl UpperExp for f16b
```

Source: [`bfloat.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/bfloat.rs#L28).
