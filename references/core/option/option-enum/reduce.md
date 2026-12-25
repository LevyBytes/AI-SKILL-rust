# `Option`: `reduce`

```rust
pub fn reduce<U, R, F>(self, other: Option<U>, f: F) -> Option<R>
where
    T: Into<R>,
    U: Into<R>,
    F: FnOnce(T, U) -> R,
```

`impl<T> Option<T>`. Nightly-only: `option_reduce`.

Reduces two options into one, using the provided function if both are `Some`.

If `self` is `Some(s)` and `other` is `Some(o)`, this method returns `Some(f(s, o))`.
Otherwise, if only one of `self` and `other` is `Some`, that one is returned.
If both `self` and `other` are `None`, `None` is returned.

## Examples

```rust
#![feature(option_reduce)]

let s12 = Some(12);
let s17 = Some(17);
let n = None;
let f = |a, b| a + b;

assert_eq!(s12.reduce(s17, f), Some(29));
assert_eq!(s12.reduce(n, f), Some(12));
assert_eq!(n.reduce(s17, f), Some(17));
assert_eq!(n.reduce(n, f), None);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L2058).
