# `Try`: rebuilding the output type from a residual

We'll also need [`FromResidual::from_residual`](../from-residual-trait.md#from_residual) to turn the residual back
into the original type.  But because it's a supertrait of `Try`, we don't
need to mention it in the bounds.  All types which implement `Try` can be
recreated from their corresponding residual, so we'll just call it:

```rust
# #![feature(try_trait_v2)]
# use std::ops::{ControlFlow, Try};
pub fn simple_try_fold_3<A, T, R: Try<Output = A>>(
    iter: impl Iterator<Item = T>,
    mut accum: A,
    mut f: impl FnMut(A, T) -> R,
) -> R {
    for x in iter {
        let cf = f(accum, x).branch();
        match cf {
            ControlFlow::Continue(a) => accum = a,
            ControlFlow::Break(r) => return R::from_residual(r),
        }
    }
    R::from_output(accum)
}
```

But this "call `branch`, then `match` on it, and `return` if it was a
`Break`" is exactly what happens inside the `?` operator.  So rather than
do all this manually, we can just use `?` instead:

```rust
# #![feature(try_trait_v2)]
# use std::ops::Try;
fn simple_try_fold<A, T, R: Try<Output = A>>(
    iter: impl Iterator<Item = T>,
    mut accum: A,
    mut f: impl FnMut(A, T) -> R,
) -> R {
    for x in iter {
        accum = f(accum, x)?;
    }
    R::from_output(accum)
}
```

Source: [`try_trait.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/try_trait.rs#L133).
