# `[resolver]`: lock file path, incompatible Rust versions and publish age

The `[resolver]` table overrides [dependency resolution behavior](../specifying-dependencies/overriding-dependencies/when-to-override.md) for local development (e.g. excludes `cargo install`).

## `resolver.lockfile-path`

* Type: string (path)
* Default: `<workspace_root>/Cargo.lock`
* Environment: `CARGO_RESOLVER_LOCKFILE_PATH`

Specifies the path to the lockfile to use when resolving dependencies.
This option is useful when working with read-only source directories.

The path must end with `Cargo.lock`.

> **MSRV:** Requires 1.97+

## `resolver.incompatible-rust-versions`

* Type: string
* Default: See [`resolver`](../specifying-dependencies/dependency-resolution/resolver-versions.md) docs
* Environment: `CARGO_RESOLVER_INCOMPATIBLE_RUST_VERSIONS`

When resolving which version of a dependency to use, select how versions with incompatible `package.rust-version`s are treated.
Values include:

- `allow`: treat `rust-version`-incompatible versions like any other version
- `fallback`: only consider `rust-version`-incompatible versions if no other version matched

Can be overridden with

- `--ignore-rust-version` CLI option
- Setting the dependency's version requirement higher than any version with a compatible `rust-version`
- Specifying the version to `cargo update` with `--precise`

See the [resolver](../specifying-dependencies/dependency-resolution/rust-version.md) chapter for more details.

> **MSRV:**
> - `allow` is supported on any version
> - `fallback` is respected as of 1.84

## `resolver.incompatible-publish-age`

* Type: string
* Default: `"deny"`
* Environment: `CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE`

When resolving the version of a dependency,
specify the behavior for versions with a `pubtime` (if present)
that is incompatible with the configured `min-publish-age`.
Values include:

- `allow`: treat pubtime-incompatible versions like any other version
- `deny`: ignore pubtime-incompatible versions unless they already exist in the lock file

See the [resolver](../specifying-dependencies/dependency-resolution/publish-age-and-yanked-versions.md#publish-age) chapter for more details.

> **MSRV:** Respected as of 1.100+

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#resolver).
