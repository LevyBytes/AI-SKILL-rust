# `VecDeque`: creating an empty deque with `new`, `with_capacity`, `try_with_capacity` and `Default`

## `new`

```rust
#[must_use]
pub const fn new() -> VecDeque<T>
```

`impl<T> VecDeque<T>`. Stable since 1.0.0; const since 1.68.0.

Creates an empty deque.

### Examples

```rust
use std::collections::VecDeque;

let deque: VecDeque<u32> = VecDeque::new();
```

## `with_capacity`

```rust
#[must_use]
pub fn with_capacity(capacity: usize) -> VecDeque<T>
```

`impl<T> VecDeque<T>`. Stable since 1.0.0.

Creates an empty deque with space for at least `capacity` elements.

### Examples

```rust
use std::collections::VecDeque;

let deque: VecDeque<i32> = VecDeque::with_capacity(10);
```

## `try_with_capacity`

```rust
pub fn try_with_capacity(capacity: usize) -> Result<VecDeque<T>, TryReserveError>
```

`impl<T> VecDeque<T>`. Nightly-only: `try_with_capacity`.

Creates an empty deque with space for at least `capacity` elements.

### Errors

Returns an error if the capacity exceeds `isize::MAX` _bytes_,
or if the allocator reports allocation failure.

### Examples

```rust
# #![feature(try_with_capacity)]
# #[allow(unused)]
# fn example() -> Result<(), std::collections::TryReserveError> {
use std::collections::VecDeque;

let deque: VecDeque<u32> = VecDeque::try_with_capacity(10)?;
# Ok(()) }
```

## `Default` for `VecDeque<T>`

```rust
impl<T> Default for VecDeque<T> {
    fn default() -> VecDeque<T>;
}
```

Stable since 1.0.0.

Creates an empty deque.

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L851).
