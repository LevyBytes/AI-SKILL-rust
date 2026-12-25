# Unsigned integer types: rounding up to a power of two with `next_power_of_two`, `checked_next_power_of_two` and `wrapping_next_power_of_two`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `next_power_of_two`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn next_power_of_two(self) -> Self
```

`impl u64`. Stable since 1.0.0; const since 1.50.0.

Returns the smallest power of two greater than or equal to `self`.

When return value overflows (i.e., `self > (1 << (N-1))` for type
`uN`), it panics in debug mode and the return value is wrapped to 0 in
release mode (the only situation in which this method can return 0).

### Examples

```rust
assert_eq!(2u64.next_power_of_two(), 2);
assert_eq!(3u64.next_power_of_two(), 4);
assert_eq!(0u64.next_power_of_two(), 1);
```

## `checked_next_power_of_two`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_next_power_of_two(self) -> Option<Self>
```

`impl u64`. Stable since 1.0.0; const since 1.50.0.

Returns the smallest power of two greater than or equal to `self`. If
the next power of two is greater than the type's maximum value,
`None` is returned, otherwise the power of two is wrapped in `Some`.

### Examples

```rust
assert_eq!(2u64.checked_next_power_of_two(), Some(2));
assert_eq!(3u64.checked_next_power_of_two(), Some(4));
assert_eq!(u64::MAX.checked_next_power_of_two(), None);
```

## `wrapping_next_power_of_two`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_next_power_of_two(self) -> Self
```

`impl u64`. Nightly-only: `wrapping_next_power_of_two`; const is nightly-only: `wrapping_next_power_of_two`.

Returns the smallest power of two greater than or equal to `n`. If
the next power of two is greater than the type's maximum value,
the return value is wrapped to `0`.

### Examples

```rust
#![feature(wrapping_next_power_of_two)]

assert_eq!(2u64.wrapping_next_power_of_two(), 2);
assert_eq!(3u64.wrapping_next_power_of_two(), 4);
assert_eq!(u64::MAX.wrapping_next_power_of_two(), 0);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
