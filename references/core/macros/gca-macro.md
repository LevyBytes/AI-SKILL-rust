# `gca!` macro

```rust
macro_rules! gca {
    ($($arg:tt)*) => { ... };
}
```

`std::gca`, also `core::gca`. Nightly-only: `gca_min_const_items`.

Creates a new style directly represented const argument.

```rust,ignore
const BAR<const N: usize>: usize = gca!(N);
const FOO<const N: usize>: usize = gca!(BAR::<N>);
```

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L1085).
