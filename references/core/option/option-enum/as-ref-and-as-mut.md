# `Option`: borrowing the value with `as_ref` and `as_mut`

## `as_ref`

```rust
pub const fn as_ref(&self) -> Option<&T>
```

`impl<T> Option<T>`. Stable since 1.0.0; const since 1.48.0.

Converts from `&Option<T>` to `Option<&T>`.

### Examples

Calculates the length of an [`Option<String>`](../../../alloc/string/string-struct/string-struct.md) as an [`Option<usize>`](../../primitive-types/integer-types/unsigned-types.md)
without moving the [`String`](../../../alloc/string/string-struct/string-struct.md). The [`map`](map.md) method takes the `self` argument by value,
consuming the original, so this technique uses `as_ref` to first take an `Option` to a
reference to the value inside the original.

```rust
let text: Option<String> = Some("Hello, world!".to_string());
// First, cast `Option<String>` to `Option<&String>` with `as_ref`,
// then consume *that* with `map`, leaving `text` on the stack.
let text_length: Option<usize> = text.as_ref().map(|s| s.len());
println!("still can print text: {text:?}");
```

## `as_mut`

```rust
pub const fn as_mut(&mut self) -> Option<&mut T>
```

`impl<T> Option<T>`. Stable since 1.0.0; const since 1.83.0.

Converts from `&mut Option<T>` to `Option<&mut T>`.

### Examples

```rust
let mut x = Some(2);
match x.as_mut() {
    Some(v) => *v = 42,
    None => {},
}
assert_eq!(x, Some(42));
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L743).
