# Nightly-only features and experimental features

## Nightly-only features

Some packages want to experiment with APIs or language features that are only
available on the Rust [nightly channel](../../../../book/appendix/stability-without-stagnation.md). However, they may not want to require
their users to also use the nightly channel. An example is [`wasm-bindgen`](https://crates.io/crates/wasm-bindgen)
which has a [`nightly` feature](https://github.com/rustwasm/wasm-bindgen/blob/0.2.69/Cargo.toml#L27) which enables an
[extended API](https://github.com/rustwasm/wasm-bindgen/blob/0.2.69/src/closure.rs#L257-L269) that uses the [`Unsize`](../../../../core/marker/unsize-trait.md) marker trait that
is only available on the nightly channel at the time of this writing.

Note that at the root of the crate it uses [`cfg_attr` to enable the nightly
feature](https://github.com/rustwasm/wasm-bindgen/blob/0.2.69/src/lib.rs#L11). Keep in mind that the [`feature` attribute](../../../../unstable-features/the-unstable-book.md)
is unrelated to Cargo features, and is used to opt-in to experimental language
features.

The [`simd_support` feature](https://github.com/rust-random/rand/blob/0.7.3/Cargo.toml#L40) of the [`rand`](https://crates.io/crates/rand) package is another example,
which relies on a dependency that only builds on the nightly channel.

## Experimental features

Some packages have new functionality that they may want to experiment with,
without having to commit to the stability of those APIs. The features are
usually documented that they are experimental, and thus may change or break in
the future, even during a minor release. An example is the [`async-std`](https://crates.io/crates/async-std)
package, which has an [`unstable` feature](https://github.com/async-rs/async-std/blob/v1.8.0/Cargo.toml#L38-L42), which [gates
new APIs](https://github.com/async-rs/async-std/blob/v1.8.0/src/macros.rs#L46) that people can opt-in to using, but may not be
completely ready to be relied upon.

Source: [`features-examples`](https://doc.rust-lang.org/1.100.1/cargo/reference/features-examples.html#nightly-only-features).
