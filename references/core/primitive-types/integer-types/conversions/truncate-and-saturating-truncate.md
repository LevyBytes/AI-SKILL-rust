# Integer types: `truncate` and `saturating_truncate`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `truncate`

```rust
#[must_use = "this returns the truncated value and does not modify the original"]
pub const fn truncate<Target>(self) -> Target
where
    Self: TruncateTarget<Target>,
```

`impl i64`. Nightly-only: `integer_widen_truncate`; const is nightly-only: `integer_widen_truncate`.

Truncate an integer to an integer of the same size or smaller, preserving the least
significant bits.

### Examples

For the signed types:

```rust
#![feature(integer_widen_truncate)]
assert_eq!(120i8, 120i64.truncate());
assert_eq!(-120i8, (-120i64).truncate());
assert_eq!(120i8, 376i32.truncate());
```

For the unsigned types:

```rust
#![feature(integer_widen_truncate)]
assert_eq!(120u8, 120u64.truncate());
assert_eq!(120u8, 376u32.truncate());
```

## `saturating_truncate`

```rust
#[must_use = "this returns the truncated value and does not modify the original"]
pub const fn saturating_truncate<Target>(self) -> Target
where
    Self: TruncateTarget<Target>,
```

`impl i64`. Nightly-only: `integer_widen_truncate`; const is nightly-only: `integer_widen_truncate`.

Truncate an integer to an integer of the same size or smaller, saturating at numeric bounds
instead of truncating.

### Examples

For the signed types:

```rust
#![feature(integer_widen_truncate)]
assert_eq!(120i8, 120i64.saturating_truncate());
assert_eq!(-120i8, (-120i64).saturating_truncate());
assert_eq!(127i8, 376i32.saturating_truncate());
assert_eq!(-128i8, (-1000i32).saturating_truncate());
```

For the unsigned types:

```rust
#![feature(integer_widen_truncate)]
assert_eq!(120u8, 120u64.saturating_truncate());
assert_eq!(255u8, 376u32.saturating_truncate());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
