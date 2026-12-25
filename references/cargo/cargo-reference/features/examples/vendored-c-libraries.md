# Vendoring of C libraries behind a feature

Some packages provide bindings to common C libraries (sometimes referred to as
["sys" crates](../../build-scripts/sys-packages.md)). Sometimes these packages give you the choice to use the
C library installed on the system, or to build it from source. For example,
the [`openssl`](https://crates.io/crates/openssl) package has a [`vendored` feature](https://github.com/sfackler/rust-openssl/blob/openssl-v0.10.31/openssl/Cargo.toml#L19) which
enables the corresponding `vendored` feature of [`openssl-sys`](https://crates.io/crates/openssl-sys). The
`openssl-sys` build script has some [conditional logic](https://github.com/sfackler/rust-openssl/blob/openssl-v0.10.31/openssl-sys/build/main.rs#L47-L54) which
causes it to build from a local copy of the OpenSSL source code instead of
using the version from the system.

The [`curl-sys`](https://crates.io/crates/curl-sys) package is another example where the [`static-curl`
feature](https://github.com/alexcrichton/curl-rust/blob/0.4.34/curl-sys/Cargo.toml#L49) causes it to build libcurl from source. Notice that
it also has a [`force-system-lib-on-osx`](https://github.com/alexcrichton/curl-rust/blob/0.4.34/curl-sys/Cargo.toml#L52) feature which forces
it [to use the system libcurl](https://github.com/alexcrichton/curl-rust/blob/0.4.34/curl-sys/build.rs#L15-L20), overriding the
static-curl setting.

Source: [`features-examples`](https://doc.rust-lang.org/1.100.1/cargo/reference/features-examples.html#vendoring-of-c-libraries).
