# `UnsafeCell`: `from_mut`

```rust
pub const fn from_mut(value: &mut T) -> &mut UnsafeCell<T>
```

`impl<T: ?Sized> UnsafeCell<T>`. Stable since 1.84.0; const since 1.84.0.

Converts from `&mut T` to `&mut UnsafeCell<T>`.

## Examples

```rust
use std::cell::UnsafeCell;

let mut val = 42;
let uc = UnsafeCell::from_mut(&mut val);

*uc.get_mut() -= 1;
assert_eq!(*uc.get_mut(), 41);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2405).
