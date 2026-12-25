# Any build script metadata: `cargo::metadata` without `links`

* Tracking Issue: [#14903](https://github.com/rust-lang/cargo/issues/3544)

Allow any build script to specify env vars via `cargo::metadata=key=value`

Depedant build scripts can access these key/value pair by reading the `CARGO_DEP_<dep>_<key>` env variable at runtime.
For build scripts of crates with a `links`, both `DEP_<links>_<key>` and `CARGO_DEP_<dep>_<key>` will be set.

Note that `dep` and `key` in `CARGO_DEP_<dep>_<key>` are uppercased and hyphens (`-`) replaced with underscores (`_`).

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#any-build-script-metadata).
