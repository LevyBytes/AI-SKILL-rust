# `Rc`: `into_inner`

```rust
pub fn into_inner(this: Self) -> Option<T>
```

`impl<T, A: Allocator> Rc<T, A>`. Stable since 1.70.0.

Returns the inner value, if the `Rc` has exactly one strong reference.

Otherwise, [`None`](../../../../core/option/option-enum/option-enum.md) is returned and the `Rc` is dropped.

This will succeed even if there are outstanding weak references.

If `Rc::into_inner` is called on every clone of this `Rc`,
it is guaranteed that exactly one of the calls returns the inner value.
This means in particular that the inner value is not dropped.

[`Rc::try_unwrap`](try-unwrap.md) is conceptually similar to `Rc::into_inner`.
And while they are meant for different use-cases, `Rc::into_inner(this)`
is in fact equivalent to [`Rc::try_unwrap(this).ok()`](try-unwrap.md).
(Note that the same kind of equivalence does **not** hold true for
[`Arc`](../../../sync/arc-struct/arc-struct.md), due to race conditions that do not apply to `Rc`!)

## Examples

```rust
use std::rc::Rc;

let x = Rc::new(3);
assert_eq!(Rc::into_inner(x), Some(3));

let x = Rc::new(4);
let y = Rc::clone(&x);

assert_eq!(Rc::into_inner(y), None);
assert_eq!(Rc::into_inner(x), Some(4));
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L1036).
