# `Try`: writing generic code such as `try_fold`

## Using `Try` in Generic Code

`Iterator::try_fold` was stabilized to call back in Rust 1.27, but
this trait is much newer.  To illustrate the various associated types and
methods, let's implement our own version.

As a reminder, an infallible version of a fold looks something like this:

```rust
fn simple_fold<A, T>(
    iter: impl Iterator<Item = T>,
    mut accum: A,
    mut f: impl FnMut(A, T) -> A,
) -> A {
    for x in iter {
        accum = f(accum, x);
    }
    accum
}
```

So instead of `f` returning just an `A`, we'll need it to return some other
type that produces an `A` in the "don't short circuit" path.  Conveniently,
that's also the type we need to return from the function.

Let's add a new generic parameter `R` for that type, and bound it to the
output type that we want:

```rust
# #![feature(try_trait_v2)]
# use std::ops::Try;
fn simple_try_fold_1<A, T, R: Try<Output = A>>(
    iter: impl Iterator<Item = T>,
    mut accum: A,
    mut f: impl FnMut(A, T) -> R,
) -> R {
    todo!()
}
```

If we get through the entire iterator, we need to wrap up the accumulator
into the return type using [`Try::from_output`](output-and-from-output.md#from_output):

```rust
# #![feature(try_trait_v2)]
# use std::ops::{ControlFlow, Try};
fn simple_try_fold_2<A, T, R: Try<Output = A>>(
    iter: impl Iterator<Item = T>,
    mut accum: A,
    mut f: impl FnMut(A, T) -> R,
) -> R {
    for x in iter {
        let cf = f(accum, x).branch();
        match cf {
            ControlFlow::Continue(a) => accum = a,
            ControlFlow::Break(_) => todo!(),
        }
    }
    R::from_output(accum)
}
```

Source: [`try_trait.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/try_trait.rs#L133).
