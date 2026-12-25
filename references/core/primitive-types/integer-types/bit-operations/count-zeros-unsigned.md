# Integer types: `count_zeros`, unsigned types

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `count_zeros`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn count_zeros(self) -> u32
```

`impl u64`. Stable since 1.0.0; const since 1.32.0.

Returns the number of zeros in the binary representation of `self`.

### Examples

For `u64` and `usize`:

```rust
let zero = 0u64;
assert_eq!(zero.count_zeros(), 64);

let max = u64::MAX;
assert_eq!(max.count_zeros(), 0);
```

For all these types:

This is heavily dependent on the width of the type, and thus
might give surprising results depending on type inference:

```rust
# fn foo(_: u8) {}
# fn bar(_: u16) {}
let lucky = 7;
foo(lucky);
assert_eq!(lucky.count_zeros(), 5);
assert_eq!(lucky.count_ones(), 3);

let lucky = 7;
bar(lucky);
assert_eq!(lucky.count_zeros(), 13);
assert_eq!(lucky.count_ones(), 3);
```

You might want to use [`Self::count_ones`](count-ones.md#count_ones) instead, or emphasize
the type you're using in the call rather than method syntax:

For `u64` and `usize`:

```rust
let small = 1;
assert_eq!(u64::count_zeros(small), 63);
```

Examples for [`u8`, `u16`, `u32` and `u128`](count-zeros-unsigned-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
