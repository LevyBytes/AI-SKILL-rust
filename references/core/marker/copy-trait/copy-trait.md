# `std::marker::Copy` trait

`std::marker::Copy`, also `core::marker::Copy`.

```rust
pub trait Copy: Clone
```

Stable since 1.0.0.

Types whose values can be duplicated simply by copying bits.

By default, variable bindings have 'move semantics.' In other
words:

```rust
#[derive(Debug)]
struct Foo;

let x = Foo;

let y = x;

// `x` has moved into `y`, and so cannot be used

// println!("{x:?}"); // error: use of moved value
```

However, if a type implements `Copy`, it instead has 'copy semantics':

```rust
// We can derive a `Copy` implementation. `Clone` is also required, as it's
// a supertrait of `Copy`.
#[derive(Debug, Copy, Clone)]
struct Foo;

let x = Foo;

let y = x;

// `y` is a copy of `x`

println!("{x:?}"); // A-OK!
```

It's important to note that in these two examples, the only difference is whether you
are allowed to access `x` after the assignment. Under the hood, both a copy and a move
can result in bits being copied in memory, although this is sometimes optimized away.

## Implementation for `&T`

```rust
impl<T: PointeeSized> Copy for &T
```

Stable since 1.0.0.

Shared references can be copied, but mutable references *cannot*!

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L454).
