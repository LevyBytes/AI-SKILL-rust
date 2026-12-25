# `cargo publish`: publish options `--dry-run`, `--no-verify`, `--allow-dirty`, `--registry` and `-p`

## Publish Options

**`--dry-run`**

Perform all checks without uploading.

**`--no-verify`**

Don’t verify the contents by building them.

**`--allow-dirty`**

Allow working directories with uncommitted VCS changes to be packaged.

**`--registry` *registry***

Name of the registry to publish to. Registry names are defined in [Cargo
config files](../../../cargo-reference/configuration/config-files-and-precedence.md). If not specified, and there is a
[`package.publish`](../../../cargo-reference/the-manifest-format/publish-field.md) field in
`Cargo.toml` with a single registry, then it will publish to that registry.
Otherwise it will use the default registry, which is defined by the
[`registry.default`](../../../cargo-reference/configuration/network-and-registries/registry-table.md#registrydefault) config key
which defaults to `crates-io`.

## Package Selection

**`-p` *spec*…**, **`--package` *spec*…**

Publish only the specified packages. See [cargo-pkgid(1)](../../manifest-commands/cargo-pkgid-command.md) for the
SPEC format. This flag may be specified multiple times and supports common Unix
glob patterns like `*`, `?` and `[]`. However, to avoid your shell accidentally
expanding glob patterns before Cargo handles them, you must use single quotes or
double quotes around each pattern.

**`--workspace`**

Publish all members in the workspace.

Source: [`cargo-publish`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-publish.html#publish-options).
