# `Option`: `map`

```rust
pub fn map<U, F>(self, f: F) -> Option<U>
where
    F: FnOnce(T) -> U,
```

`impl<T> Option<T>`. Stable since 1.0.0; const is nightly-only: `const_option_ops`.

Maps an `Option<T>` to `Option<U>` by applying a function to a contained value (if `Some`) or returns `None` (if `None`).

## Examples

Calculates the length of an [`Option<String>`](../../../alloc/string/string-struct/string-struct.md) as an
[`Option<usize>`](../../primitive-types/integer-types/unsigned-types.md), consuming the original:

```rust
let maybe_some_string = Some(String::from("Hello, World!"));
// `Option::map` takes self *by value*, consuming `maybe_some_string`
let maybe_some_len = maybe_some_string.map(|s| s.len());
assert_eq!(maybe_some_len, Some(13));

let x: Option<&str> = None;
assert_eq!(x.map(|s| s.len()), None);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1160).
