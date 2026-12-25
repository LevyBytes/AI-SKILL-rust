# `Try`: `Output` and `from_output`

## `Output`

```rust
type Output
```

Required. Nightly-only: `try_trait_v2`; const is nightly-only: `const_try`.

The type of the value produced by `?` when *not* short-circuiting.

## `from_output`

```rust
fn from_output(output: Self::Output) -> Self
```

Required. Nightly-only: `try_trait_v2`; const is nightly-only: `const_try`.

Constructs the type from its `Output` type.

This should be implemented consistently with the `branch` method
such that applying the `?` operator will get back the original value:
`Try::from_output(x).branch() --> ControlFlow::Continue(x)`.

### Examples

```rust
#![feature(try_trait_v2)]
use std::ops::Try;

assert_eq!(<Result<_, String> as Try>::from_output(3), Ok(3));
assert_eq!(<Option<_> as Try>::from_output(4), Some(4));
assert_eq!(
    <std::ops::ControlFlow<String, _> as Try>::from_output(5),
    std::ops::ControlFlow::Continue(5),
);

# fn make_question_mark_work() -> Option<()> {
assert_eq!(Option::from_output(4)?, 4);
# None }
# make_question_mark_work();

// This is used, for example, on the accumulator in `try_fold`:
let r = std::iter::empty().try_fold(4, |_, ()| -> Option<_> { unreachable!() });
assert_eq!(r, Some(4));
```

Source: [`try_trait.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/try_trait.rs#L136).
