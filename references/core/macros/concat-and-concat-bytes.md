# `concat!` and `concat_bytes!` macros

## `concat!`

```rust
macro_rules! concat {
    ($($e:expr),* $(,)?) => { ... };
}
```

`std::concat`, also `core::concat`. Stable since 1.0.0.

Concatenates literals into a static string slice.

This macro takes any number of comma-separated literals, yielding an
expression of type `&'static str` which represents all of the literals
concatenated left-to-right.

Integer and floating point literals are [stringified](stringify-macro.md) in order to be
concatenated.

### Examples

```rust
let s = concat!("test", 10, 'b', true);
assert_eq!(s, "test10btrue");
```

## `concat_bytes!`

```rust
macro_rules! concat_bytes {
    ($($e:literal),+ $(,)?) => { ... };
}
```

`std::concat_bytes`, also `core::concat_bytes`. Nightly-only: `concat_bytes`.

Concatenates literals into a byte slice.

This macro takes any number of comma-separated literals, and concatenates them all into
one, yielding an expression of type `&[u8; _]`, which represents all of the literals
concatenated left-to-right. The literals passed can be any combination of:

- byte literals (`b'r'`)
- byte strings (`b"Rust"`)
- arrays of bytes/numbers (`[b'A', 66, b'C']`)

### Examples

```rust
#![feature(concat_bytes)]

# fn main() {
let s: &[u8; 6] = concat_bytes!(b'A', b"BC", [68, b'E', 70]);
assert_eq!(s, b"ABCDEF");
# }
```

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L1159).
