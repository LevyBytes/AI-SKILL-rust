# `TypeId`: `of`

```rust
#[must_use]
pub const fn of<T: ?Sized + 'static>() -> TypeId
```

`impl TypeId`. Stable since 1.0.0; const since 1.91.0.

Returns the `TypeId` of the generic type parameter.

## Examples

```rust
use std::any::{Any, TypeId};

fn is_string<T: ?Sized + Any>(_s: &T) -> bool {
    TypeId::of::<String>() == TypeId::of::<T>()
}

assert_eq!(is_string(&0), false);
assert_eq!(is_string(&"cookie monster".to_string()), true);
```

Source: [`any.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/any.rs#L767).
