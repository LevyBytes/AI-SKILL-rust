# `Iterator`: `try_for_each`

```rust
fn try_for_each<F, R>(&mut self, f: F) -> R
where
    Self: Sized,
    F: FnMut(Self::Item) -> R,
    R: Try<Output = ()>,
```

Provided. Stable since 1.27.0.

An iterator method that applies a fallible function to each item in the
iterator, stopping at the first error and returning that error.

This can also be thought of as the fallible form of [`for_each()`](for-each.md)
or as the stateless version of [`try_fold()`](try-fold.md).

## Examples

```rust
use std::fs::rename;
use std::io::{stdout, Write};
use std::path::Path;

let data = ["no_tea.txt", "stale_bread.json", "torrential_rain.png"];

let res = data.iter().try_for_each(|x| writeln!(stdout(), "{x}"));
assert!(res.is_ok());

let mut it = data.iter().cloned();
let res = it.try_for_each(|x| rename(x, Path::new(x).with_extension("old")));
assert!(res.is_err());
// It short-circuited, so the remaining items are still in the iterator:
assert_eq!(it.next(), Some("stale_bread.json"));
```

The [`ControlFlow`](../../../ops/early-return/control-flow-enum/control-flow-enum.md) type can be used with this method for the situations
in which you'd use `break` and `continue` in a normal loop:

```rust
use std::ops::ControlFlow;

let r = (2..100).try_for_each(|x| {
    if 323 % x == 0 {
        return ControlFlow::Break(x)
    }

    ControlFlow::Continue(())
});
assert_eq!(r, ControlFlow::Break(17));
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2541).
