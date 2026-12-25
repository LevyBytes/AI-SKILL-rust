# Integer types: keeping one outermost set bit with `isolate_highest_one` and `isolate_lowest_one`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `isolate_highest_one`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn isolate_highest_one(self) -> Self
```

`impl i64`. Stable since 1.97.0; const since 1.97.0.

Returns `self` with only the most significant bit set, or `0` if
the input is `0`.

### Examples

```rust
let n: i64 = 0b_01100100;

assert_eq!(n.isolate_highest_one(), 0b_01000000);
assert_eq!(0_i64.isolate_highest_one(), 0);
```

## `isolate_lowest_one`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn isolate_lowest_one(self) -> Self
```

`impl i64`. Stable since 1.97.0; const since 1.97.0.

Returns `self` with only the least significant bit set, or `0` if
the input is `0`.

### Examples

```rust
let n: i64 = 0b_01100100;

assert_eq!(n.isolate_lowest_one(), 0b_00000100);
assert_eq!(0_i64.isolate_lowest_one(), 0);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
