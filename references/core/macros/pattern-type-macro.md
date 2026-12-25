# `pattern_type!` macro

```rust
macro_rules! pattern_type {
    ($($arg:tt)*) => { ... };
}
```

`core::pattern_type`. Nightly-only: `pattern_type_macro`.

Creates a pattern type.

```rust,ignore
type Positive = std::pat::pattern_type!(i32 is 1..);
```

Source: [`pat.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pat.rs#L13).
