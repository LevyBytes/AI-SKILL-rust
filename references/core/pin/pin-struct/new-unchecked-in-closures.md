# `Pin::new_unchecked`: pinning variables captured by a closure

## Pinning of closure captures

Particular care is required when using `Pin::new_unchecked` in a closure:
`Pin::new_unchecked(&mut var)` where `var` is a by-value (moved) closure capture
implicitly makes the promise that the closure itself is pinned, and that *all* uses
of this closure capture respect that pinning.

```rust
use std::pin::Pin;
use std::task::Context;
use std::future::Future;

fn move_pinned_closure(mut x: impl Future, cx: &mut Context<'_>) {
    // Create a closure that moves `x`, and then internally uses it in a pinned way.
    let mut closure = move || unsafe {
        let _ignore = Pin::new_unchecked(&mut x).poll(cx);
    };
    // Call the closure, so the future can assume it has been pinned.
    closure();
    // Move the closure somewhere else. This also moves `x`!
    let mut moved = closure;
    // Calling it again means we polled the future from two different locations,
    // violating the pinning API contract.
    moved(); // Potential UB ⚠️
}
```

When passing a closure to another API, it might be moving the closure any time, so
`Pin::new_unchecked` on closure captures may only be used if the API explicitly documents
that the closure is pinned.

The better alternative is to avoid all that trouble and do the pinning in the outer function
instead (here using the [`pin!`](../pin-macro.md) macro):

```rust
use std::pin::pin;
use std::task::Context;
use std::future::Future;

fn move_pinned_closure(mut x: impl Future, cx: &mut Context<'_>) {
    let mut x = pin!(x);
    // Create a closure that captures `x: Pin<&mut _>`, which is safe to move.
    let mut closure = move || {
        let _ignore = x.as_mut().poll(cx);
    };
    // Call the closure, so the future can assume it has been pinned.
    closure();
    // Move the closure somewhere else.
    let mut moved = closure;
    // Calling it again here is fine (except that we might be polling a future that already
    // returned `Poll::Ready`, but that is a separate problem).
    moved();
}
```

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1351).
