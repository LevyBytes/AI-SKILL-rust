# `LazyCell`: `get` and `get_mut`

## `get_mut`

```rust
pub fn get_mut(this: &mut LazyCell<T, F>) -> Option<&mut T>
```

`impl<T, F> LazyCell<T, F>`. Stable since 1.94.0.

Returns a mutable reference to the value if initialized. Otherwise (if uninitialized or
poisoned), returns `None`.

### Examples

```rust
use std::cell::LazyCell;

let mut lazy = LazyCell::new(|| 92);

assert_eq!(LazyCell::get_mut(&mut lazy), None);
let _ = LazyCell::force(&lazy);
*LazyCell::get_mut(&mut lazy).unwrap() = 44;
assert_eq!(*lazy, 44);
```

## `get`

```rust
pub fn get(this: &LazyCell<T, F>) -> Option<&T>
```

`impl<T, F> LazyCell<T, F>`. Stable since 1.94.0.

Returns a reference to the value if initialized. Otherwise (if uninitialized or poisoned),
returns `None`.

### Examples

```rust
use std::cell::LazyCell;

let lazy = LazyCell::new(|| 92);

assert_eq!(LazyCell::get(&lazy), None);
let _ = LazyCell::force(&lazy);
assert_eq!(LazyCell::get(&lazy), Some(&92));
```

Source: [`lazy.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/lazy.rs#L277).
