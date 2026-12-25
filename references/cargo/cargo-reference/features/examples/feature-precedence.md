# Feature precedence for mutually exclusive features

Some packages may have mutually-exclusive features. One option to handle this
is to prefer one feature over another. The [`log`](https://crates.io/crates/log) package is an example. It
has [several features](https://github.com/rust-lang/log/blob/0.4.11/Cargo.toml#L29-L42) for choosing the maximum logging level at
compile-time described [here](https://docs.rs/log/0.4.11/log/#compile-time-filters). It uses [`cfg-if`](https://crates.io/crates/cfg-if) to [choose a
precedence](https://github.com/rust-lang/log/blob/0.4.11/src/lib.rs#L1422-L1448). If multiple features are enabled, the higher "max"
levels will be preferred over the lower levels.

Source: [`features-examples`](https://doc.rust-lang.org/1.100.1/cargo/reference/features-examples.html#feature-precedence).
