# JSON schema of a package version in the index

Each line in a package file contains a JSON object that describes a published
version of the package. The following is a pretty-printed example with comments
explaining the format of the entry.

The full example is in [index-json-schema-example.js](../../../../../assets/cargo/index-json-schema-example.js), 115 lines.

The JSON objects should not be modified after they are added except for the
`yanked` field whose value may change at any time.

> [!IMPORTANT]
> The index JSON format has subtle differences from the JSON format of the [Publish API](publish-endpoint.md) and [`cargo metadata`](../../../cargo-commands/manifest-commands/cargo-metadata-command.md).
> If you are using one of those as a source to generate index entries, you are encouraged to carefully inspect the documentation differences between them.
>
> For the [Publish API](publish-endpoint.md), the differences are:
>
> * `deps`
>     * `name` --- When the dependency is [renamed](../../specifying-dependencies/renaming-dependencies.md) in `Cargo.toml`, the publish API puts the original package name in the `name` field and the aliased name in the `explicit_name_in_toml` field.
>       The index places the aliased name in the `name` field, and the original package name in the `package` field.
>     * `req` --- The Publish API field is called `version_req`.
> * `cksum` --- The publish API does not specify the checksum, it must be computed by the registry before adding to the index.
> * `features` --- Some features may be placed in the `features2` field.
>   Note: This is only a legacy requirement for [crates.io](https://crates.io/); other registries should not need to bother with modifying the features map.
>   The `v` field indicates the presence of the `features2` field.
> * The publish API includes several other fields, such as `description` and `readme`, which don't appear in the index.
>   These are intended to make it easier for a registry to obtain the metadata about the crate to display on a website without needing to extract and parse the `.crate` file.
>   This additional information is typically added to a database on the registry server.
> * Although `rust_version` is included here, [crates.io](https://crates.io/) will ignore this field
>   and instead read it from the `Cargo.toml` contained in the `.crate` file.
>
> For [`cargo metadata`](../../../cargo-commands/manifest-commands/cargo-metadata-command.md), the differences are:
>
> * `vers` --- The `cargo metadata` field is called `version`.
> * `deps`
>   * `name` --- When the dependency is [renamed](../../specifying-dependencies/renaming-dependencies.md) in `Cargo.toml`, `cargo metadata` puts the original package name in the `name` field and the aliased name in the `rename` field.
>     The index places the aliased name in the `name` field, and the original package name in the `package` field.
>   * `default_features` --- The `cargo metadata` field is called `uses_default_features`.
>   * `registry` --- `cargo metadata` uses a value of `null` to indicate that the dependency comes from [crates.io](https://crates.io/).
>     The index uses a value of `null` to indicate that the dependency comes from the same registry as the index.
>     When creating an index entry, a registry other than [crates.io](https://crates.io/) should translate a value of `null` to be `https://github.com/rust-lang/crates.io-index` and translate a URL that matches the current index to be `null`.
>   * `cargo metadata` includes some extra fields, such as `source` and `path`.
> * The index includes additional fields such as `yanked`, `cksum`, and `v`.

Source: [`registry-index`](https://doc.rust-lang.org/1.100.1/cargo/reference/registry-index.html#json-schema).
