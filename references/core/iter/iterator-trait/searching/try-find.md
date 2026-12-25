# `Iterator`: `try_find`

```rust
fn try_find<R>(
    &mut self,
    f: impl FnMut(&Self::Item) -> R,
) -> <R::Residual as Residual<Option<Self::Item>>>::TryType
where
    Self: Sized,
    R: Try<Output = bool, Residual: Residual<Option<Self::Item>>>,
```

Provided. Nightly-only: `try_find`.

Applies function to the elements of iterator and returns
the first true result or the first error.

The return type of this method depends on the return type of the closure.
If you return `Result<bool, E>` from the closure, you'll get a `Result<Option<Self::Item>, E>`.
If you return `Option<bool>` from the closure, you'll get an `Option<Option<Self::Item>>`.

## Examples

```rust
#![feature(try_find)]

let a = ["1", "2", "lol", "NaN", "5"];

let is_my_num = |s: &str, search: i32| -> Result<bool, std::num::ParseIntError> {
    Ok(s.parse::<i32>()? == search)
};

let result = a.into_iter().try_find(|&s| is_my_num(s, 2));
assert_eq!(result, Ok(Some("2")));

let result = a.into_iter().try_find(|&s| is_my_num(s, 5));
assert!(result.is_err());
```

This also supports other types which implement [`Try`](../../../ops/early-return/try-trait/try-trait.md), not just [`Result`](../../../result/result-enum/result-enum.md).

```rust
#![feature(try_find)]

use std::num::NonZero;

let a = [3, 5, 7, 4, 9, 0, 11u32];
let result = a.into_iter().try_find(|&x| NonZero::new(x).map(|y| y.is_power_of_two()));
assert_eq!(result, Some(Some(4)));
let result = a.into_iter().take(3).try_find(|&x| NonZero::new(x).map(|y| y.is_power_of_two()));
assert_eq!(result, Some(None));
let result = a.into_iter().rev().try_find(|&x| NonZero::new(x).map(|y| y.is_power_of_two()));
assert_eq!(result, None);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3048).
