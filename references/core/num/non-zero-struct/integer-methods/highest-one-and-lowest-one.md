# `NonZero` integers: index of the outermost set bits with `highest_one` and `lowest_one`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `highest_one`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn highest_one(self) -> u32
```

`impl NonZero<i64>`. Stable since 1.97.0; const since 1.97.0.

Returns the index of the highest bit set to one in `self`.

For the unsigned types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn highest_one(self) -> u32
```

`impl NonZero<u64>`. Stable since 1.97.0; const since 1.97.0.

Returns the index of the highest bit set to one in `self`.

Note that this is equivalent to [`ilog2`](ilog2-and-ilog10.md#ilog2).

### Examples

```rust
# use core::num::NonZero;
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
assert_eq!(NonZero::<i64>::new(0b1)?.highest_one(), 0);
assert_eq!(NonZero::<i64>::new(0b1_0000)?.highest_one(), 4);
assert_eq!(NonZero::<i64>::new(0b1_1111)?.highest_one(), 4);
# Some(())
# }
```

## `lowest_one`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn lowest_one(self) -> u32
```

`impl NonZero<i64>`. Stable since 1.97.0; const since 1.97.0.

Returns the index of the lowest bit set to one in `self`.

### Examples

```rust
# use core::num::NonZero;
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
assert_eq!(NonZero::<i64>::new(0b1)?.lowest_one(), 0);
assert_eq!(NonZero::<i64>::new(0b1_0000)?.lowest_one(), 4);
assert_eq!(NonZero::<i64>::new(0b1_1111)?.lowest_one(), 0);
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
