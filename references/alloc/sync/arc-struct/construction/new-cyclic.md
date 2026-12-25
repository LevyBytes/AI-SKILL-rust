# `Arc`: `new_cyclic`

```rust
pub fn new_cyclic<F>(data_fn: F) -> Arc<T>
where
    F: FnOnce(&Weak<T>) -> T,
```

`impl<T> Arc<T>`. Stable since 1.60.0.

Constructs a new `Arc<T>` while giving you a `Weak<T>` to the allocation,
to allow you to construct a `T` which holds a weak pointer to itself.

Generally, a structure circularly referencing itself, either directly or
indirectly, should not hold a strong reference to itself to prevent a memory leak.
Using this function, you get access to the weak pointer during the
initialization of `T`, before the `Arc<T>` is created, such that you can
clone and store it inside the `T`.

`new_cyclic` first allocates the managed allocation for the `Arc<T>`,
then calls your closure, giving it a `Weak<T>` to this allocation,
and only afterwards completes the construction of the `Arc<T>` by placing
the `T` returned from your closure into the allocation.

Since the new `Arc<T>` is not fully-constructed until `Arc<T>::new_cyclic`
returns, calling [`upgrade`](../../weak-struct/upgrade.md) on the weak reference inside your closure will
fail and result in a `None` value.

## Panics

If `data_fn` panics, the panic is propagated to the caller, and the
temporary [`Weak<T>`](../../weak-struct/weak-struct.md) is dropped normally.

## Example

```rust
# #![allow(dead_code)]
use std::sync::{Arc, Weak};

struct Gadget {
    me: Weak<Gadget>,
}

impl Gadget {
    /// Constructs a reference counted Gadget.
    fn new() -> Arc<Self> {
        // `me` is a `Weak<Gadget>` pointing at the new allocation of the
        // `Arc` we're constructing.
        Arc::new_cyclic(|me| {
            // Create the actual struct here.
            Gadget { me: me.clone() }
        })
    }

    /// Returns a reference counted pointer to Self.
    fn me(&self) -> Arc<Self> {
        self.me.upgrade().unwrap()
    }
}
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L510).
