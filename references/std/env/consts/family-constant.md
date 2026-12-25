# `std::env::consts::FAMILY` constant

```rust
pub const FAMILY: &str = os::FAMILY;
```

`std::env::consts::FAMILY`. Stable since 1.0.0.

A string describing the family of the operating system.
An example value may be: `"unix"`, or `"windows"`.

This value may be an empty string if the family is unknown.

Full list of possible values

* `"unix"`
* `"windows"`
* `"itron"`
* `"wasm"`
* `""`

Source: [`env.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/env.rs#L1069).
