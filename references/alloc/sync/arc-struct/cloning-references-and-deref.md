# `Arc`: cloning references and `Deref` behavior

## Cloning references

Creating a new reference from an existing reference-counted pointer is done using the
`Clone` trait implemented for [`Arc<T>`](arc-struct.md) and [`Weak<T>`](../weak-struct/weak-struct.md).

```rust
use std::sync::Arc;
let foo = Arc::new(vec![1.0, 2.0, 3.0]);
// The two syntaxes below are equivalent.
let a = foo.clone();
let b = Arc::clone(&foo);
// a, b, and foo are all Arcs that point to the same memory location
```

### `Deref` behavior

`Arc<T>` automatically dereferences to `T` (via the [`Deref`](../../../core/ops/deref-trait/deref-trait-and-example.md) trait),
so you can call `T`'s methods on a value of type `Arc<T>`. To avoid name
clashes with `T`'s methods, the methods of `Arc<T>` itself are associated
functions, called using [fully qualified syntax](../../../book/advanced-features/advanced-traits/two-traits-and-a-type-with-the-same-method-name.md):

```rust
use std::sync::Arc;

let my_arc = Arc::new(());
let my_weak = Arc::downgrade(&my_arc);
```

`Arc<T>`'s implementations of traits like `Clone` may also be called using
fully qualified syntax. Some people prefer to use fully qualified syntax,
while others prefer using method-call syntax.

```rust
use std::sync::Arc;

let arc = Arc::new(());
// Method-call syntax
let arc2 = arc.clone();
// Fully qualified syntax
let arc3 = Arc::clone(&arc);
```

[`Weak<T>`](../weak-struct/weak-struct.md) does not auto-dereference to `T`, because the inner value may have
already been dropped.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L274).
