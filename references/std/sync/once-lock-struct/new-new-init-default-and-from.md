# `OnceLock`: `new`, `new_init`, `Default` and `From`

## `new`

```rust
#[must_use]
pub const fn new() -> OnceLock<T>
```

`impl<T> OnceLock<T>`. Stable since 1.70.0; const since 1.70.0.

Creates a new uninitialized cell.

## `new_init`

```rust
#[must_use]
pub const fn new_init(init_value: T) -> OnceLock<T>
```

`impl<T> OnceLock<T>`. Nightly-only: `once_lock_new_init`.

Creates a new initialized cell.

This is equivalent to `OnceLock::from(value)`, but can be used in
const contexts, unlike the `From` implementation.

### Examples

```rust
#![feature(once_lock_new_init)]
use std::sync::OnceLock;

static CELL: OnceLock<i32> = OnceLock::new_init(1);

assert_eq!(CELL.get(), Some(&1));

// Already initialized, so this closure never runs.
assert_eq!(CELL.get_or_init(|| panic!("Kaboom!")), &1);
```

## `Default` for `OnceLock<T>`

```rust
impl<T> Default for OnceLock<T> {
    fn default() -> OnceLock<T>;
}
```

Stable since 1.70.0; const is nightly-only: `const_default`.

Creates a new uninitialized cell.

### Example

```rust
use std::sync::OnceLock;

fn main() {
    assert_eq!(OnceLock::<()>::new(), OnceLock::default());
}
```

## `From<T>` for `OnceLock<T>`

```rust
impl<T> From<T> for OnceLock<T> {
    fn from(value: T) -> Self;
}
```

Stable since 1.70.0.

Creates a new cell with its contents set to `value`.

### Example

```rust
use std::sync::OnceLock;

# fn main() -> Result<(), i32> {
let a = OnceLock::from(3);
let b = OnceLock::new();
b.set(3)?;
assert_eq!(a, b);
Ok(())
# }
```

Source: [`once_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once_lock.rs#L140).
