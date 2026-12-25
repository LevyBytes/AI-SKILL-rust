# `std::sync::Weak`: a dangling pointer with `new`, `new_in` and `Default`, and its `allocator`

## `new`

```rust
#[must_use]
pub const fn new() -> Weak<T>
```

`impl<T> Weak<T>`. Stable since 1.10.0; const since 1.73.0.

Constructs a new `Weak<T>`, without allocating any memory.
Calling [`upgrade`](upgrade.md) on the return value always gives [`None`](../../../core/option/option-enum/option-enum.md).

### Examples

```rust
use std::sync::Weak;

let empty: Weak<i64> = Weak::new();
assert!(empty.upgrade().is_none());
```

## `new_in`

```rust
pub fn new_in(alloc: A) -> Weak<T, A>
```

`impl<T, A: Allocator> Weak<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Weak<T, A>`, without allocating any memory, technically in the provided
allocator.
Calling [`upgrade`](upgrade.md) on the return value always gives [`None`](../../../core/option/option-enum/option-enum.md).

### Examples

```rust
#![feature(allocator_ext)]

use std::sync::Weak;
use std::alloc::System;

let empty: Weak<i64, _> = Weak::new_in(System);
assert!(empty.upgrade().is_none());
```

## `allocator`

```rust
pub fn allocator(&self) -> &A
```

`impl<T: ?Sized, A: Allocator> Weak<T, A>`. Nightly-only: `allocator_ext`.

Returns a reference to the underlying allocator.

## `Default` for `Weak<T>`

```rust
impl<T> Default for Weak<T> {
    fn default() -> Weak<T>;
}
```

Stable since 1.10.0.

Constructs a new `Weak<T>`, without allocating memory.
Calling [`upgrade`](upgrade.md) on the return value always
gives [`None`](../../../core/option/option-enum/option-enum.md).

### Examples

```rust
use std::sync::Weak;

let empty: Weak<i64> = Default::default();
assert!(empty.upgrade().is_none());
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L3129).
