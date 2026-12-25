# Feature documentation and discovery

You are encouraged to document which features are available in your package.
This can be done by adding [doc comments](../../../rustdoc/how-to-write-documentation/crate-front-page.md) at the top of `lib.rs`. As an
example, see the [regex crate source](https://github.com/rust-lang/regex/blob/1.4.2/src/lib.rs#L488-L583), which when rendered can be viewed on
[docs.rs](https://docs.rs/regex/1.4.2/regex/#crate-features). If you have other documentation, such as a user
guide, consider adding the documentation there (for example, see [serde.rs](https://serde.rs/feature-flags.html)).
If you have a binary project, consider documenting the features in the README
or other documentation for the project (for example, see [sccache](https://github.com/mozilla/sccache/blob/0.2.13/README.md#build-requirements)).

Clearly documenting the features can set expectations about features that are
considered "unstable" or otherwise shouldn't be used. For example, if there is
an optional dependency, but you don't want users to explicitly list that
optional dependency as a feature, exclude it from the documented list.

Documentation published on [docs.rs](https://docs.rs/) can use metadata in `Cargo.toml` to
control which features are enabled when the documentation is built. See
[docs.rs metadata documentation](https://docs.rs/about/metadata) for more details.

> [!NOTE]
> Rustdoc has experimental support for annotating the documentation
> to indicate which features are required to use certain APIs. See the
> `doc_cfg` documentation for more details. An example is the [`syn`
> documentation], where you can see colored boxes which note which features
> are required to use it.

## Discovering features

When features are documented in the library API, this can make it easier for
your users to discover which features are available and what they do. If the
feature documentation for a package isn't readily available, you can look at
the `Cargo.toml` file, but sometimes it can be hard to track it down. The
crate page on [crates.io](https://crates.io/) has a link to the source repository if available.
Tools like [`cargo vendor`](../../cargo-commands/manifest-commands/cargo-vendor-command.md) or [cargo-clone-crate](https://crates.io/crates/cargo-clone-crate) can be used to download the
source and inspect it.

Source: [`features`](https://doc.rust-lang.org/1.100.1/cargo/reference/features.html#feature-documentation-and-discovery).
