# `TypeId`: `points_to` and `points_mutably`

## `points_to`

```rust
pub const fn points_to(self) -> Option<TypeId>
```

`impl TypeId`. Nightly-only: `type_info`.

Given a `TypeId` that represents a pointer this returns the `TypeId`
which that pointer points to. When called on anything else this returns
None.

```rust
#![feature(type_info)]
use std::any::TypeId;

assert_eq!(
    const { TypeId::of::<&i32>().points_to() },
    const { Some(TypeId::of::<i32>()) },
);

assert_eq!(
    const { TypeId::of::<*const i32>().points_to() },
    const { Some(TypeId::of::<i32>()) },
);
```

## `points_mutably`

```rust
pub const fn points_mutably(self) -> bool
```

`impl TypeId`. Nightly-only: `type_info`.

Given a `TypeId` that represents a pointer returns whether that pointer is mutable.
When called on anything else this returns `false`.

```rust
#![feature(type_info)]
use std::any::TypeId;

assert!(const { TypeId::of::<&mut i32>().points_mutably() });
assert!(const { !TypeId::of::<&i32>().points_mutably() });

assert!(!const { TypeId::of::<*const i32>().points_mutably() });
assert!(const { TypeId::of::<*mut i32>().points_mutably() });
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L602).
