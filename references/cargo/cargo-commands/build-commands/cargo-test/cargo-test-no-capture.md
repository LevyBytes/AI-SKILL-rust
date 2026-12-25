# `cargo test`: showing the output of passing tests with `--no-capture`

## Display Options

By default the Rust test harness hides output from test execution to keep
results readable. Test output can be recovered (e.g., for debugging) by passing
`--no-capture` to the test binaries:

```
cargo test -- --no-capture
```

Source: [`cargo-test`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-test.html#display-options).
