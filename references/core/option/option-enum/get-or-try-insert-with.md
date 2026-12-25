# `Option`: `get_or_try_insert_with`

```rust
pub fn get_or_try_insert_with<'a, R, F>(
    &'a mut self,
    f: F,
) -> <R::Residual as Residual<&'a mut T>>::TryType
where
    F: FnOnce() -> R,
    R: Try<Output = T, Residual: Residual<&'a mut T>>,
```

`impl<T> Option<T>`. Nightly-only: `option_get_or_try_insert_with`.

If the option is `None`, calls the closure and inserts its output if successful.

If the closure returns a residual value such as `Err` or `None`,
that residual value is returned and nothing is inserted.

If the option is `Some`, nothing is inserted.

Unless a residual is returned, a mutable reference to the value
of the option will be output.

## Examples

```rust
#![feature(option_get_or_try_insert_with)]
let mut o1: Option<u32> = None;
let mut o2: Option<u8> = None;

let number = "12345";

assert_eq!(o1.get_or_try_insert_with(|| number.parse()).copied(), Ok(12345));
assert!(o2.get_or_try_insert_with(|| number.parse()).is_err());
assert_eq!(o1, Some(12345));
assert_eq!(o2, None);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1862).
