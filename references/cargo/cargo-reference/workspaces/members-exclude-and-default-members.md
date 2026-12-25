# The `members`, `exclude` and `default-members` fields of a workspace

## The `members` and `exclude` fields

The `members` and `exclude` fields define which packages are members of
the workspace:

```toml
[workspace]
members = ["member1", "path/to/member2", "crates/*"]
exclude = ["crates/foo", "path/to/other"]
```

All [`path` dependencies](../specifying-dependencies/path-dependencies.md#specifying-path-dependencies) residing in the workspace directory automatically
become members. Additional members can be listed with the `members` key, which
should be an array of strings containing directories with `Cargo.toml` files.

The `members` list also supports [globs](https://docs.rs/glob/0.3.0/glob/struct.Pattern.html) to match multiple paths, using
typical filename glob patterns like `*` and `?`.

> [!TIP]
> Keep all member packages in a flat directory (commonly `crates/`)
> and use a glob pattern for the `members` field, e.g.
> `members = ["crates/*"]`. This minimizes churn in maintaining the `members` list.

The `exclude` key can be used to prevent paths from being included in a
workspace. This can be useful if some path dependencies aren't desired to be
in the workspace at all, or using a glob pattern and you want to remove a
directory.

When inside a subdirectory within the workspace, Cargo will automatically
search the parent directories for a `Cargo.toml` file with a `[workspace]`
definition to determine which workspace to use. The [`package.workspace`](../the-manifest-format/workspace-field.md)
manifest key can be used in member crates to point at a workspace's root to
override this automatic search. The manual setting can be useful if the member
is not inside a subdirectory of the workspace root.

### Package selection

In a workspace, package-related Cargo commands like [`cargo build`](../../cargo-commands/build-commands/cargo-build/cargo-build-description.md) can use
the `-p` / `--package` or `--workspace` command-line flags to determine which
packages to operate on. If neither of those flags are specified, Cargo will
use the package in the current working directory. However, if the current directory is
a workspace root, the [`default-members`](#the-default-members-field) will be used.

## The `default-members` field

The `default-members` field specifies paths of [members](#the-members-and-exclude-fields) to
operate on when in the workspace root and the package selection flags are not
used:

```toml
[workspace]
members = ["path/to/member1", "path/to/member2", "path/to/member3/*"]
default-members = ["path/to/member2", "path/to/member3/foo"]
```

> [!NOTE]
> When a [root package](root-package-and-virtual-manifest.md#root-package) is present,
> you can only operate on it using `--package` and `--workspace` flags.

When unspecified, the [root package](root-package-and-virtual-manifest.md#root-package) will be used.
In the case of a [virtual workspace](root-package-and-virtual-manifest.md#virtual-workspace), all members will be used
(as if `--workspace` were specified on the command-line).

Source: [`workspaces`](https://doc.rust-lang.org/1.100.1/cargo/reference/workspaces.html#the-members-and-exclude-fields).
