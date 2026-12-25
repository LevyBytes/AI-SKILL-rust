# `std::sync::Arc` struct: Breaking cycles with `Weak`

## Breaking cycles with `Weak`

The [`downgrade`](downgrade.md) method can be used to create a non-owning
[`Weak`](../weak-struct/weak-struct.md) pointer. A [`Weak`](../weak-struct/weak-struct.md) pointer can be [`upgrade`](../weak-struct/upgrade.md)d
to an `Arc`, but this will return [`None`](../../../core/option/option-enum/option-enum.md) if the value stored in the allocation has
already been dropped. In other words, `Weak` pointers do not keep the value
inside the allocation alive; however, they *do* keep the allocation
(the backing store for the value) alive.

A cycle between `Arc` pointers will never be deallocated. For this reason,
[`Weak`](../weak-struct/weak-struct.md) is used to break cycles. For example, a tree could have
strong `Arc` pointers from parent nodes to children, and [`Weak`](../weak-struct/weak-struct.md)
pointers from children back to their parents.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L274).
