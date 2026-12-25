# `Option`: `inspect`

```rust
pub fn inspect<F>(self, f: F) -> Self
where
    F: FnOnce(&T),
```

`impl<T> Option<T>`. Stable since 1.76.0; const is nightly-only: `const_option_ops`.

Calls a function with a reference to the contained value if [`Some`](option-enum.md).

Returns the original option.

## Examples

```rust
let list = vec![1, 2, 3];

// prints "got: 2"
let x = list
    .get(1)
    .inspect(|x| println!("got: {x}"))
    .expect("list should be long enough");

// prints nothing
list.get(5).inspect(|x| println!("got: {x}"));
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1191).
