# `VecDeque`: using a custom allocator with `new_in`, `with_capacity_in` and `allocator`

## `new_in`

```rust
pub const fn new_in(alloc: A) -> VecDeque<T, A>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Nightly-only: `allocator_ext`.

Creates an empty deque.

### Examples

```rust
# #![feature(allocator_ext)]

use std::collections::VecDeque;
use std::alloc::Global;

let deque: VecDeque<i32> = VecDeque::new_in(Global);
```

## `with_capacity_in`

```rust
pub fn with_capacity_in(capacity: usize, alloc: A) -> VecDeque<T, A>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Nightly-only: `allocator_ext`.

Creates an empty deque with space for at least `capacity` elements.

### Examples

```rust
# #![feature(allocator_ext)]

use std::collections::VecDeque;
use std::alloc::Global;

let deque: VecDeque<i32> = VecDeque::with_capacity_in(10, Global);
```

## `allocator`

```rust
pub fn allocator(&self) -> &A
```

`impl<T, A: Allocator> VecDeque<T, A>`. Nightly-only: `allocator_ext`.

Returns a reference to the underlying allocator.

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L916).
