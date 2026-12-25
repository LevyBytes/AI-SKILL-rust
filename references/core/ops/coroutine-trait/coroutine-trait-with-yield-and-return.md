# `std::ops::Coroutine` trait with its `Yield` and `Return` types

## `std::ops::Coroutine` trait

```rust
#[must_use = "coroutines are lazy and do nothing unless resumed"]
pub trait Coroutine<R = ()>
```

`std::ops::Coroutine`, also `core::ops::Coroutine`.

Nightly-only: `coroutine_trait`.

The trait implemented by builtin coroutine types.

Coroutines are currently an
experimental language feature in Rust. Added in [RFC 2033](https://github.com/rust-lang/rfcs/pull/2033) coroutines are
currently intended to primarily provide a building block for async/await
syntax but will likely extend to also providing an ergonomic definition for
iterators and other primitives.

The syntax and semantics for coroutines is unstable and will require a
further RFC for stabilization. At this time, though, the syntax is
closure-like:

```rust
#![feature(coroutines)]
#![feature(coroutine_trait)]
#![feature(stmt_expr_attributes)]

use std::ops::{Coroutine, CoroutineState};
use std::pin::Pin;

fn main() {
    let mut coroutine = #[coroutine] || {
        yield 1;
        "foo"
    };

    match Pin::new(&mut coroutine).resume(()) {
        CoroutineState::Yielded(1) => {}
        _ => panic!("unexpected return from resume"),
    }
    match Pin::new(&mut coroutine).resume(()) {
        CoroutineState::Complete("foo") => {}
        _ => panic!("unexpected return from resume"),
    }
}
```

More documentation of coroutines can be found in the [unstable book](../../../unstable-features/language-features/async-const-and-coroutines/coroutines-feature.md).

## `Yield`

```rust
type Yield
```

Required. Nightly-only: `coroutine_trait`.

The type of value this coroutine yields.

This associated type corresponds to the `yield` expression and the
values which are allowed to be returned each time a coroutine yields.
For example an iterator-as-a-coroutine would likely have this type as
`T`, the type being iterated over.

## `Return`

```rust
type Return
```

Required. Nightly-only: `coroutine_trait`.

The type of value this coroutine returns.

This corresponds to the type returned from a coroutine either with a
`return` statement or implicitly as the last expression of a coroutine
literal. For example futures would use this as `Result<T, E>` as it
represents a completed future.

Source: [`coroutine.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/coroutine.rs#L73).
