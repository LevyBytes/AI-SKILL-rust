# `std::rc::Rc` struct

`std::rc::Rc`, also `alloc::rc::Rc`.

```rust
pub struct Rc<T: ?Sized, A: Allocator = Global> { /* private fields */ }
```

Stable since 1.0.0.

A single-threaded reference-counting pointer. 'Rc' stands for 'Reference
Counted'.

See the [module-level documentation](../rc-module.md) for more details.

The inherent methods of `Rc` are all associated functions, which means
that you have to call them as e.g., [`Rc::get_mut(&mut value)`](inner-value/get-mut.md) instead of
`value.get_mut()`. This avoids conflicts with methods of the inner type `T`.

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L324).
