# `str`: `repeat`

```rust
pub fn repeat(&self, n: usize) -> String
```

`impl str`. Stable since 1.16.0.

Creates a new [`String`](../string/string-struct/string-struct.md) by repeating a string `n` times.

## Panics

This function will panic if the capacity would overflow.

## Examples

Basic usage:

```rust
assert_eq!("abc".repeat(4), String::from("abcabcabcabc"));
```

A panic upon overflow:

```rust,should_panic
// this will panic at runtime
let huge = "0123456789abcdef".repeat(usize::MAX);
```

Source: [`str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/str.rs#L825).
