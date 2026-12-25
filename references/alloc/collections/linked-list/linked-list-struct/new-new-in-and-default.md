# `LinkedList`: creating an empty list with `new`, `new_in` and `Default`

## `new`

```rust
#[must_use]
pub const fn new() -> Self
```

`impl<T> LinkedList<T>`. Stable since 1.0.0; const since 1.39.0.

Creates an empty `LinkedList`.

### Examples

```rust
use std::collections::LinkedList;

let list: LinkedList<u32> = LinkedList::new();
```

## `new_in`

```rust
pub const fn new_in(alloc: A) -> Self
```

`impl<T, A: Allocator> LinkedList<T, A>`. Nightly-only: `allocator_ext`.

Constructs an empty `LinkedList<T, A>`.

### Examples

```rust
#![feature(allocator_ext)]

use std::alloc::System;
use std::collections::LinkedList;

let list: LinkedList<i32, System> = LinkedList::new_in(System);
```

## `Default` for `LinkedList<T>`

```rust
impl<T> Default for LinkedList<T> {
    fn default() -> Self;
}
```

Stable since 1.0.0.

Creates an empty `LinkedList<T>`.

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L458).
