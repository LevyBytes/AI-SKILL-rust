# Integer types: `checked_truncate`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `checked_truncate`

```rust
#[must_use = "this returns the truncated value and does not modify the original"]
pub const fn checked_truncate<Target>(self) -> Option<Target>
where
    Self: TruncateTarget<Target>,
```

`impl i64`. Nightly-only: `integer_widen_truncate`; const is nightly-only: `integer_widen_truncate`.

Truncate an integer to an integer of the same size or smaller, returning `None` if the value
is outside the bounds of the smaller type.

### Examples

For the signed types:

```rust
#![feature(integer_widen_truncate)]
assert_eq!(Some(120i8), 120i64.checked_truncate());
assert_eq!(Some(-120i8), (-120i64).checked_truncate());
assert_eq!(None, 376i32.checked_truncate::<i8>());
assert_eq!(None, (-1000i32).checked_truncate::<i8>());
```

For the unsigned types:

```rust
#![feature(integer_widen_truncate)]
assert_eq!(Some(120u8), 120u64.checked_truncate());
assert_eq!(None, 376u32.checked_truncate::<u8>());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
