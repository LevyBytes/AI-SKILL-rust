# `TypeId`: `is_signed`

```rust
pub const fn is_signed(self) -> bool
```

`impl TypeId`. Nightly-only: `type_info`.

Returns `true` if the type represented by this `TypeId` is an signed integer.

For everything else this returns false.

## Examples

```rust
#![feature(type_info)]
use std::any::TypeId;

assert_eq!(const { TypeId::of::<i32>().is_signed() }, true);
assert_eq!(const { TypeId::of::<u8>().is_signed() }, false);
assert_eq!(const { TypeId::of::<bool>().is_signed() }, false);
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L274).
