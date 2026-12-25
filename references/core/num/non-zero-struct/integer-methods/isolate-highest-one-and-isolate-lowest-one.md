# `NonZero` integers: keeping one outermost set bit with `isolate_highest_one` and `isolate_lowest_one`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `isolate_highest_one`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn isolate_highest_one(self) -> Self
```

`impl NonZero<i64>`. Stable since 1.97.0; const since 1.97.0.

Returns `self` with only the most significant bit set.

### Example

```rust
# use core::num::NonZero;
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let a = NonZero::<i64>::new(0b_01100100)?;
let b = NonZero::<i64>::new(0b_01000000)?;

assert_eq!(a.isolate_highest_one(), b);
# Some(())
# }
```

## `isolate_lowest_one`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn isolate_lowest_one(self) -> Self
```

`impl NonZero<i64>`. Stable since 1.97.0; const since 1.97.0.

Returns `self` with only the least significant bit set.

### Example

```rust
# use core::num::NonZero;
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let a = NonZero::<i64>::new(0b_01100100)?;
let b = NonZero::<i64>::new(0b_00000100)?;

assert_eq!(a.isolate_lowest_one(), b);
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
