# `cargo doc`: choosing packages and targets with `-p`, `--workspace`, `--lib`, `--bin` and `--example`

## Package Selection

**`-p` *spec*…**, **`--package` *spec*…**

Document only the specified packages. See [cargo-pkgid(1)](../../manifest-commands/cargo-pkgid-command.md) for the
SPEC format. This flag may be specified multiple times and supports common Unix
glob patterns like `*`, `?` and `[]`. However, to avoid your shell accidentally
expanding glob patterns before Cargo handles them, you must use single quotes or
double quotes around each pattern.

**`--workspace`**

Document all members in the workspace.

## Target Selection

When no target selection options are given, `cargo doc` will document all
binary and library targets of the selected package. The binary will be skipped
if its name is the same as the lib target. Binaries are skipped if they have
`required-features` that are missing.

The default behavior can be changed by setting `doc = false` for the target in
the manifest settings. Using target selection options will ignore the `doc`
flag and will always document the given target.

**`--lib`**

Document the package’s library.

**`--bin` *name*…**

Document the specified binary. This flag may be specified multiple times
and supports common Unix glob patterns.

**`--bins`**

Document all binary targets.

**`--example` *name*…**

Document the specified example. This flag may be specified multiple times
and supports common Unix glob patterns.

**`--examples`**

Document all example targets.

Source: [`cargo-doc`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-doc.html#package-selection).
