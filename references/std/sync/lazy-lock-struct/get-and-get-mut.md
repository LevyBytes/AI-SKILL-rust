# `LazyLock`: `get` and `get_mut`

## `get_mut`

```rust
pub fn get_mut(this: &mut LazyLock<T, F>) -> Option<&mut T>
```

`impl<T, F> LazyLock<T, F>`. Stable since 1.94.0.

Returns a mutable reference to the value if initialized. Otherwise (if uninitialized or
poisoned), returns `None`.

### Examples

```rust
use std::sync::LazyLock;

let mut lazy = LazyLock::new(|| 92);

assert_eq!(LazyLock::get_mut(&mut lazy), None);
let _ = LazyLock::force(&lazy);
*LazyLock::get_mut(&mut lazy).unwrap() = 44;
assert_eq!(*lazy, 44);
```

## `get`

```rust
pub fn get(this: &LazyLock<T, F>) -> Option<&T>
```

`impl<T, F> LazyLock<T, F>`. Stable since 1.94.0.

Returns a reference to the value if initialized. Otherwise (if uninitialized or poisoned),
returns `None`.

### Examples

```rust
use std::sync::LazyLock;

let lazy = LazyLock::new(|| 92);

assert_eq!(LazyLock::get(&lazy), None);
let _ = LazyLock::force(&lazy);
assert_eq!(LazyLock::get(&lazy), Some(&92));
```

Source: [`lazy_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/lazy_lock.rs#L283).
