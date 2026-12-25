# Shared cache across workspaces with `sccache`

A third party tool, [sccache](https://github.com/mozilla/sccache), can be used to share built dependencies across
different workspaces.

To setup `sccache`, install it with `cargo install --locked sccache` and set
`RUSTC_WRAPPER` environment variable to `sccache` before invoking Cargo. If
you use bash, it makes sense to add `export RUSTC_WRAPPER=sccache` to
`.bashrc`. Alternatively, you can set [`build.rustc-wrapper`](configuration/compiler-settings/build-rustc-wrapper-and-rustdoc.md#buildrustc-wrapper) in the [Cargo
configuration](configuration/config-files-and-precedence.md). Refer to sccache documentation for more details.

Source: [`build-cache`](https://doc.rust-lang.org/1.100.1/cargo/reference/build-cache.html#shared-cache).
