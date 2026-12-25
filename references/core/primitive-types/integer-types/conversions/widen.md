# Integer types: `widen` to a type of the same size or larger

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the widened value and does not modify the original"]
pub const fn widen<Target>(self) -> Target
where
    Self: WidenTarget<Target>,
```

`impl i64`. Nightly-only: `integer_widen_truncate`; const is nightly-only: `integer_widen_truncate`.

Widen to an integer of the same size or larger, preserving its value.

## Examples

For the signed types:

```rust
#![feature(integer_widen_truncate)]
assert_eq!(120i128, 120i8.widen());
assert_eq!(-120i128, (-120i8).widen());
```

For the unsigned types:

```rust
#![feature(integer_widen_truncate)]
assert_eq!(120u128, 120u8.widen());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
