# `Coroutine`: `resume`

```rust
fn resume(self: Pin<&mut Self>, arg: R) -> CoroutineState<Self::Yield, Self::Return>
```

Required. Nightly-only: `coroutine_trait`.

Resumes the execution of this coroutine.

This function will resume execution of the coroutine or start execution
if it hasn't already. This call will return back into the coroutine's
last suspension point, resuming execution from the latest `yield`. The
coroutine will continue executing until it either yields or returns, at
which point this function will return.

## Return value

The `CoroutineState` enum returned from this function indicates what
state the coroutine is in upon returning. If the `Yielded` variant is
returned then the coroutine has reached a suspension point and a value
has been yielded out. Coroutines in this state are available for
resumption at a later point.

If `Complete` is returned then the coroutine has completely finished
with the value provided. It is invalid for the coroutine to be resumed
again.

## Panics

This function may panic if it is called after the `Complete` variant has
been returned previously. While coroutine literals in the language are
guaranteed to panic on resuming after `Complete`, this is not guaranteed
for all implementations of the `Coroutine` trait.

Source: [`coroutine.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/coroutine.rs#L119).
