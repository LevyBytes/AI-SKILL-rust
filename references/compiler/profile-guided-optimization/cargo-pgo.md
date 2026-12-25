# Community maintained tools: `cargo-pgo`

As an alternative to directly using the compiler for Profile-Guided
Optimization, you may choose to go with `cargo-pgo`, which has an intuitive
command-line API and saves you the trouble of doing all the manual work. You can
read more about it in [cargo-pgo repository](https://github.com/Kobzol/cargo-pgo). For now, `cargo-pgo`
supports only Instrumentation PGO.

For the sake of completeness, here are the corresponding steps using
`cargo-pgo` for Instrumentation PGO:

```bash
# Install if you haven't already
cargo install --locked cargo-pgo

cargo pgo build
cargo pgo optimize
```

These steps will do the following just as before:

1. Build an instrumented binary from the source code.
2. Run the instrumented binary to gather PGO profiles.
3. Use the gathered PGO profiles from the last step
   to build an optimized binary.

Source: [`profile-guided-optimization`](https://doc.rust-lang.org/1.100.1/rustc/profile-guided-optimization.html#community-maintained-tools).
