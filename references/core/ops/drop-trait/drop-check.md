# `Drop`: how destructors interact with the borrow checker

## Drop check

Dropping interacts with the borrow checker in subtle ways: when a type `T` is being implicitly
dropped as some variable of this type goes out of scope, the borrow checker needs to ensure that
calling `T`'s destructor at this moment is safe. In particular, it also needs to be safe to
recursively drop all the fields of `T`. For example, it is crucial that code like the following
is being rejected:

```rust,compile_fail,E0597
use std::cell::Cell;

struct S<'a>(Cell<Option<&'a S<'a>>>, Box<i32>);
impl Drop for S<'_> {
    fn drop(&mut self) {
        if let Some(r) = self.0.get() {
            // Print the contents of the `Box` in `r`.
            println!("{}", r.1);
        }
    }
}

fn main() {
    // Set up two `S` that point to each other.
    let s1 = S(Cell::new(None), Box::new(42));
    let s2 = S(Cell::new(Some(&s1)), Box::new(42));
    s1.0.set(Some(&s2));
    // Now they both get dropped. But whichever is the 2nd one
    // to be dropped will access the `Box` in the first one,
    // which is a use-after-free!
}
```

The Nomicon discusses the need for [drop check in more detail](../../../unsafe-rust/ownership/drop-check/drop-order-and-the-outlives-relationship.md).

To reject such code, the "drop check" analysis determines which types and lifetimes need to
still be live when `T` gets dropped. The exact details of this analysis are not yet
stably guaranteed and **subject to change**. Currently, the analysis works as follows:

- If `T` has no drop glue, then trivially nothing is required to be live. This is the case if
  neither `T` nor any of its (recursive) fields have a destructor (`impl Drop`). [`PhantomData`](../../marker/phantom-data-struct/phantom-data-struct-and-layout.md),
  arrays of length 0 and [`ManuallyDrop`](../../mem/manually-drop-struct/manually-drop-struct.md) are considered to never have a destructor, no matter
  their field type.
- If `T` has drop glue, then, for all types `U` that are *owned* by any field of `T`,
  recursively add the types and lifetimes that need to be live when `U` gets dropped. The set of
  owned types is determined by recursively traversing `T`:
  - Recursively descend through `PhantomData`, `Box`, tuples, and arrays (excluding arrays of
    length 0).
  - Stop at reference and raw pointer types as well as function pointers and function items;
    they do not own anything.
  - Stop at non-composite types (type parameters that remain generic in the current context and
    base types such as integers and `bool`); these types are owned.
  - When hitting an ADT with `impl Drop`, stop there; this type is owned.
  - When hitting an ADT without `impl Drop`, recursively descend to its fields. (For an `enum`,
    consider all fields of all variants.)
- Furthermore, if `T` implements `Drop`, then all generic (lifetime and type) parameters of `T`
  must be live.

In the above example, the last clause implies that `'a` must be live when `S<'a>` is dropped,
and hence the example is rejected. If we remove the `impl Drop`, the liveness requirement
disappears and the example is accepted.

There exists an unstable way for a type to opt-out of the last clause; this is called "drop
check eyepatch" or `may_dangle`. For more details on this nightly-only feature, see the
[discussion in the Nomicon](../../../unsafe-rust/ownership/phantom-data/how-std-vec-uses-may-dangle-with-phantom-data.md#an-exception-the-special-case-of-the-standard-library-and-its-unstable-may_dangle).

Source: [`drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/drop.rs#L209).
