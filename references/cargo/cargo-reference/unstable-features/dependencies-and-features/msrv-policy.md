# `msrv-policy`: what remains of the MSRV-aware features

- [RFC: MSRV-aware Resolver](https://rust-lang.github.io/rfcs/3537-msrv-resolver.html)
- [#9930](https://github.com/rust-lang/cargo/issues/9930) (MSRV-aware resolver)

Catch-all unstable feature for MSRV-aware cargo features under
[RFC 2495](https://github.com/rust-lang/rfcs/pull/2495).

## MSRV-aware cargo add

This was stabilized in 1.79 in [#13608](https://github.com/rust-lang/cargo/pull/13608).

## MSRV-aware resolver

This was stabilized in 1.84 in [#14639](https://github.com/rust-lang/cargo/pull/14639).

## Convert `incompatible_toolchain` error into a lint

Unimplemented

## `--update-rust-version` flag for `cargo add`, `cargo update`

Unimplemented

## `package.rust-version = "toolchain"`

Unimplemented

## Update `cargo new` template to set `package.rust-version = "toolchain"`

Unimplemented

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#msrv-policy).
