# Possibly-breaking: changing the minimum version of Rust required

Introducing the use of new features in a new release of Rust can break
projects that are using older versions of Rust. This also includes using new
features in a new release of Cargo, and requiring the use of a nightly-only
feature in a crate that previously worked on stable.

It is generally recommended to treat this as a minor change, rather than as
a major change, for [various reasons](https://github.com/rust-lang/api-guidelines/discussions/231). It
is usually relatively easy to update to a newer version of Rust. Rust also has
a rapid 6-week release cycle, and some projects will provide compatibility
within a window of releases (such as the current stable release plus N
previous releases). Just keep in mind that some large projects may not be able
to update their Rust toolchain rapidly.

Mitigation strategies:

* Document your package’s minimum-supported Rust version by setting
  [`package.rust-version`](../../the-manifest-format/rust-version/field-and-its-uses.md), allowing Cargo’s dependency resolution to
  attempt to [select older versions of your package](../../specifying-dependencies/dependency-resolution/rust-version.md) when needed.
  Be sure to consider the [support expectations](../../the-manifest-format/rust-version/support-expectations.md) when doing so.
* Use [Cargo features](../../features/defining-features.md) to make the new features opt-in.
* Provide a large window of support for older releases.
* Copy the source of new standard library items if possible so that you
  can continue to use an older version but take advantage of the new feature.
* Provide a separate branch of older minor releases that can receive backports
  of important bugfixes.
* Keep an eye out for the [`[cfg(version(..))]`](https://github.com/rust-lang/rust/issues/64796) and
  [`#[cfg(accessible(..))]`](https://github.com/rust-lang/rust/issues/64797) features which provide an opt-in
  mechanism for new features. These are currently unstable and only available
  in the nightly channel.

Source: [`semver`](https://doc.rust-lang.org/1.100.1/cargo/reference/semver.html#env-new-rust).
