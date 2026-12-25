# `std::num::Saturating<T>`: the type and its inner value

`std::num::Saturating`, also `core::num::Saturating`.

```rust
#[repr(transparent)]
pub struct Saturating<T>(pub T);
```

Stable since 1.74.0.

Provides intentionally-saturating arithmetic on `T`.

Operations like `+` on `u32` values are intended to never overflow,
and in some debug configurations overflow is detected and results
in a panic. While most arithmetic falls into this category, some
code explicitly expects and relies upon saturating arithmetic.

Saturating arithmetic can be achieved either through methods like
`saturating_add`, or through the `Saturating<T>` type, which says that
all standard arithmetic operations on the underlying value are
intended to have saturating semantics.

The underlying value can be retrieved through the `.0` index of the
`Saturating` tuple.

## Examples

```rust
use std::num::Saturating;

let max = Saturating(u32::MAX);
let one = Saturating(1u32);

assert_eq!(u32::MAX, (max + one).0);
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L38).
