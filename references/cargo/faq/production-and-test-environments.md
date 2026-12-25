# Does Cargo support environments, like `production` or `test`?

We support environments through the use of [profiles](../cargo-reference/profiles/defining-and-changing-profiles.md) to support:

* environment-specific flags (like `-g --opt-level=0` for development
  and `--opt-level=3` for production).
* environment-specific dependencies (like `hamcrest` for test assertions).
* environment-specific `#[cfg]`
* a `cargo test` command

Source: [`faq`](https://doc.rust-lang.org/1.100.1/cargo/faq.html#does-cargo-support-environments-like-production-or-test).
