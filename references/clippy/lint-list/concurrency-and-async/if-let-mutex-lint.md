# `clippy::if_let_mutex` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.45.0.

Message: locking a `Mutex` in an `if let` block can cause deadlocks

## What it does

Checks for `Mutex::lock` calls in `if let` expression
with lock calls in any of the else blocks.

## Disabled starting in Edition 2024

This lint is effectively disabled starting in
Edition 2024 as `if let ... else` scoping was reworked
such that this is no longer an issue. See
[Proposal: stabilize if_let_rescope for Edition 2024](https://github.com/rust-lang/rust/issues/131154)

## Why is this bad?

The Mutex lock remains held for the whole
`if let ... else` block and deadlocks.

## Example

```rust,ignore
if let Ok(thing) = mutex.lock() {
    do_thing();
} else {
    mutex.lock();
}
```

Should be written

```rust,ignore
let locked = mutex.lock();
if let Ok(thing) = locked {
    do_thing(thing);
} else {
    use_locked(locked);
}
```

Source: [`if_let_mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/if_let_mutex.rs#L12).
