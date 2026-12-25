# Enable the experimental parallel frontend with `-Zthreads`

Recommendation: Add to your `.cargo/config.toml`:

```toml
[build]
rustflags = "-Zthreads=8"
```

This [`rustflags`](../../cargo-reference/configuration/compiler-settings/build-rustflags-and-rustdocflags.md#buildrustflags) will enable the [parallel frontend](https://blog.rust-lang.org/2023/11/09/parallel-rustc/) of the Rust compiler, and tell it to use `n` threads. The value of `n` should be chosen according to the number of cores available on your system, although there are diminishing returns. We recommend using at most `8` threads.

Trade-offs:

- ✅ Faster build times (both `cargo check` and `cargo build`)
- ❌ **Requires using nightly Rust and an [unstable Rust feature](https://github.com/rust-lang/rust/issues/113349)**

Source: [`build-performance`](https://doc.rust-lang.org/1.100.1/cargo/guide/build-performance.html#enable-the-experimental-parallel-frontend).
