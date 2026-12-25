# `String`: creating an empty string with `new` and `Default`

## `new`

```rust
#[must_use]
pub const fn new() -> String
```

`impl String`. Stable since 1.0.0; const since 1.39.0.

Creates a new empty `String`.

Given that the `String` is empty, this will not allocate any initial
buffer. While that means that this initial operation is very
inexpensive, it may cause excessive allocation later when you add
data. If you have an idea of how much data the `String` will hold,
consider the [`with_capacity`](with-capacity-and-try-with-capacity.md#with_capacity) method to prevent excessive
re-allocation.

### Examples

```rust
let s = String::new();
```

## `Default` for `String`

```rust
impl Default for String {
    fn default() -> String;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Creates an empty `String`.

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L446).
