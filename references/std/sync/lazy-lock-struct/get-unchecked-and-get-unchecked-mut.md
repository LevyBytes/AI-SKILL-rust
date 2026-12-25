# `LazyLock`: `get_unchecked` and `get_unchecked_mut`

## `get_unchecked`

```rust
pub unsafe fn get_unchecked(this: &LazyLock<T, F>) -> &T
```

`impl<T, F> LazyLock<T, F>`. Nightly-only: `once_lazy_lock_get_unchecked`.

Returns a shared reference to the value stored in the `LazyLock` without
checking whether it has been initialized.

### Safety

The lazy value must be initialized before calling this function.

### Examples

```rust
#![feature(once_lazy_lock_get_unchecked)]

use std::sync::LazyLock;

let lazy = LazyLock::new(|| 42);

// Initialize the lazy.
let _ = &*lazy;

let value = unsafe { LazyLock::get_unchecked(&lazy) };
assert_eq!(*value, 42);
```

## `get_unchecked_mut`

```rust
pub unsafe fn get_unchecked_mut(this: &mut LazyLock<T, F>) -> &mut T
```

`impl<T, F> LazyLock<T, F>`. Nightly-only: `once_lazy_lock_get_unchecked`.

Returns a mutable reference to the value stored in the `LazyLock` without
checking whether it has been initialized.

### Safety

The lazy value must be initialized before calling this function.

### Examples

```rust
#![feature(once_lazy_lock_get_unchecked)]

use std::sync::LazyLock;

let mut lazy = LazyLock::new(|| 42);

// Initialize the lazy.
let _ = &*lazy;

let value = unsafe { LazyLock::get_unchecked_mut(&mut lazy) };
*value = 100;

assert_eq!(*lazy, 100);
```

Source: [`lazy_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/lazy_lock.rs#L346).
