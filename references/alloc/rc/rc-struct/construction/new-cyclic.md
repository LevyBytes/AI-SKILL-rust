# `Rc`: `new_cyclic`

```rust
pub fn new_cyclic<F>(data_fn: F) -> Rc<T>
where
    F: FnOnce(&Weak<T>) -> T,
```

`impl<T> Rc<T>`. Stable since 1.60.0.

Constructs a new `Rc<T>` while giving you a `Weak<T>` to the allocation,
to allow you to construct a `T` which holds a weak pointer to itself.

Generally, a structure circularly referencing itself, either directly or
indirectly, should not hold a strong reference to itself to prevent a memory leak.
Using this function, you get access to the weak pointer during the
initialization of `T`, before the `Rc<T>` is created, such that you can
clone and store it inside the `T`.

`new_cyclic` first allocates the managed allocation for the `Rc<T>`,
then calls your closure, giving it a `Weak<T>` to this allocation,
and only afterwards completes the construction of the `Rc<T>` by placing
the `T` returned from your closure into the allocation.

Since the new `Rc<T>` is not fully-constructed until `Rc<T>::new_cyclic`
returns, calling [`upgrade`](../../weak-struct/upgrade.md) on the weak reference inside your closure will
fail and result in a `None` value.

## Panics

If `data_fn` panics, the panic is propagated to the caller, and the
temporary [`Weak<T>`](../../weak-struct/weak-struct.md) is dropped normally.

## Examples

```rust
# #![allow(dead_code)]
use std::rc::{Rc, Weak};

struct Gadget {
    me: Weak<Gadget>,
}

impl Gadget {
    /// Constructs a reference counted Gadget.
    fn new() -> Rc<Self> {
        // `me` is a `Weak<Gadget>` pointing at the new allocation of the
        // `Rc` we're constructing.
        Rc::new_cyclic(|me| {
            // Create the actual struct here.
            Gadget { me: me.clone() }
        })
    }

    /// Returns a reference counted pointer to Self.
    fn me(&self) -> Rc<Self> {
        self.me.upgrade().unwrap()
    }
}
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L495).
