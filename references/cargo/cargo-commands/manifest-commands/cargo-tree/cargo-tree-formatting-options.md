# `cargo tree`: packages with `-p` and `--workspace`, and formatting options `--charset`, `--format` and `--prefix`

## Package Selection

**`-p` *spec*…**, **`--package` *spec*…**

Display only the specified packages. See [cargo-pkgid(1)](../cargo-pkgid-command.md) for the
SPEC format. This flag may be specified multiple times and supports common Unix
glob patterns like `*`, `?` and `[]`. However, to avoid your shell accidentally
expanding glob patterns before Cargo handles them, you must use single quotes or
double quotes around each pattern.

**`--workspace`**

Display all members in the workspace.

## Tree Formatting Options

**`--charset` *charset***

Chooses the character set to use for the tree. Valid values are “utf8” or
“ascii”. When unspecified, cargo will auto-select a value.

**`-f` *format***, **`--format` *format***

Set the format string for each package. The default is “{p}”.

This is an arbitrary string which will be used to display each package. The following
strings will be replaced with the corresponding value:

- `{p}`, `{package}` - The package name.
- `{l}`, `{license}` - The package license.
- `{r}`, `{repository}` - The package repository URL.
- `{f}`, `{features}` - Comma-separated list of package features that are enabled.
- `{lib}` - The name, as used in a `use` statement, of the package’s library.

**`--prefix` *prefix***

Sets how each line is displayed. The *prefix* value can be one of:

- `indent` (default) - Shows each line indented as a tree.
- `depth` - Show as a list, with the numeric depth printed before each entry.
- `none` - Show as a flat list.

Source: [`cargo-tree`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-tree.html#package-selection).
