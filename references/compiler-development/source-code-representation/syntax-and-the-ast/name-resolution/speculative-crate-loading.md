# Speculative crate loading for import suggestions

To give useful errors, rustc suggests importing paths into scope if they're
not found.
How does it do this?
It looks through every module of every crate and looks for possible matches.
This even includes crates that haven't yet been loaded!

Eagerly loading crates to include import suggestions that haven't yet been
loaded is called _speculative crate loading_, because any errors it encounters
shouldn't be reported: [`rustc_resolve`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_resolve/index.html) decided to load them, not the user.
The function that does this is [`lookup_import_candidates`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_resolve/struct.Resolver.html#method.lookup_import_candidates) and lives in
[`rustc_resolve::diagnostics`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_resolve/diagnostics/index.html).

To tell the difference between speculative loads and loads initiated by the
user, [`rustc_resolve`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_resolve/index.html) passes around a `record_used` parameter, which is `false` when
the load is speculative.

Source: [`name-resolution`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/name-resolution.md#speculative-crate-loading).
