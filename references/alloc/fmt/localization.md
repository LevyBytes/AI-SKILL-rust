# `std::fmt`: no localization

## Localization

In some programming languages, the behavior of string formatting functions
depends on the operating system's locale setting. The format functions
provided by Rust's standard library do not have any concept of locale and
will produce the same results on all systems regardless of user
configuration.

For example, the following code will always print `1.5` even if the system
locale uses a decimal separator other than a dot.

```rust
println!("The value is {}", 1.5);
```

Source: [`fmt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/fmt.rs).
