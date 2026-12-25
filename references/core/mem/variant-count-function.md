# `std::mem::variant_count` function

```rust
#[must_use]
pub const fn variant_count<T>() -> usize
```

`std::mem::variant_count`, also `core::mem::variant_count`. Nightly-only: `variant_count`; const is nightly-only: `variant_count`.

Returns the number of variants in the enum type `T`.

If `T` is not an enum, calling this function will not result in undefined behavior, but the
return value is unspecified. Equally, if `T` is an enum with more variants than `usize::MAX`
the return value is unspecified. Uninhabited variants will be counted.

Note that an enum may be expanded with additional variants in the future
as a non-breaking change, for example if it is marked `#[non_exhaustive]`,
which will change the result of this function.

## Examples

```rust
# #![feature(variant_count)]

use std::mem;

enum Void {}
enum Foo { A(&'static str), B(i32), C(i32) }

assert_eq!(mem::variant_count::<Void>(), 0);
assert_eq!(mem::variant_count::<Foo>(), 3);

assert_eq!(mem::variant_count::<Option<!>>(), 2);
assert_eq!(mem::variant_count::<Result<!, !>>(), 2);
```

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L1457).
