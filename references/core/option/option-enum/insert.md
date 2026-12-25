# `Option`: `insert`

```rust
#[must_use = "if you intended to set a value, consider assignment instead"]
pub fn insert(&mut self, value: T) -> &mut T
```

`impl<T> Option<T>`. Stable since 1.53.0; const is nightly-only: `const_option_ops`.

Inserts `value` into the option, then returns a mutable reference to it.

If the option already contains a value, the old value is dropped.

See also [`Option::get_or_insert`](get-or-insert.md#get_or_insert), which doesn't update the value if
the option already contains [`Some`](option-enum.md).

## Example

```rust
let mut opt = None;
let val = opt.insert(1);
assert_eq!(*val, 1);
assert_eq!(opt.unwrap(), 1);
let val = opt.insert(2);
assert_eq!(*val, 2);
*val = 3;
assert_eq!(opt.unwrap(), 3);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1720).
