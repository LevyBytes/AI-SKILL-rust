# `Vec`: `capacity`

```rust
pub const fn capacity(&self) -> usize
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0; const since 1.87.0.

Returns the total number of elements the vector can hold without
reallocating.

## Examples

```rust
let mut vec: Vec<i32> = Vec::with_capacity(10);
vec.push(42);
assert!(vec.capacity() >= 10);
```

A vector with zero-sized elements will always have a capacity of usize::MAX:

```rust
#[derive(Clone)]
struct ZeroSized;

fn main() {
    assert_eq!(std::mem::size_of::<ZeroSized>(), 0);
    let v = vec![ZeroSized; 0];
    assert_eq!(v.capacity(), usize::MAX);
}
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L1356).
