# Re-exporting dependency features and a proc-macro companion package

## Re-exporting dependency features

It can be convenient to re-export the features from a dependency. This allows
the user depending on the crate to control those features without needing to
specify those dependencies directly. For example, [`regex`](https://crates.io/crates/regex) [re-exports the
features](https://github.com/rust-lang/regex/blob/1.4.2/Cargo.toml#L65-L89) from the [`regex_syntax`](https://github.com/rust-lang/regex/blob/1.4.2/regex-syntax/Cargo.toml#L17-L32)
package. Users of `regex` don't need to know about the `regex_syntax` package,
but they can still access the features it contains.

## Proc-macro companion package

Some packages have a proc-macro that is intimately tied with it. However, not
all users will need to use the proc-macro. By making the proc-macro an
optional-dependency, this allows you to conveniently choose whether or not it
is included. This is helpful, because sometimes the proc-macro version must
stay in sync with the parent package, and you don't want to force the users to
have to specify both dependencies and keep them in sync.

An example is [`serde`](https://crates.io/crates/serde) which has a [`derive`](https://github.com/serde-rs/serde/blob/v1.0.118/serde/Cargo.toml#L34-L35) feature which
enables the [`serde_derive`](https://crates.io/crates/serde_derive) proc-macro. The `serde_derive` crate is very
tightly tied to `serde`, so it uses an [equals version
requirement](https://github.com/serde-rs/serde/blob/v1.0.118/serde/Cargo.toml#L17) to ensure they stay in sync.

Source: [`features-examples`](https://doc.rust-lang.org/1.100.1/cargo/reference/features-examples.html#re-exporting-dependency-features).
