# `test::test::parse_opts` function

```rust
pub fn parse_opts(args: &[String]) -> Option<Result<TestOpts, String>>
```

`test::test::parse_opts`. Nightly-only: `test`.

Parses command line arguments into test options.
Returns `None` if help was requested (since we only show help message and don't run tests),
returns `Some(Err(..))` if provided arguments are incorrect,
otherwise creates a `TestOpts` object and returns it.

Source: [`cli.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/cli.rs#L200).
