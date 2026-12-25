# `cargo tree`: tree options `--invert`, `--prune`, `--depth`, `--no-dedupe`, `--duplicates`, `--edges` and `--target`

**`-i` *spec***, **`--invert` *spec***

Show the reverse dependencies for the given package. This flag will invert
the tree and display the packages that depend on the given package.

Note that in a workspace, by default it will only display the package’s
reverse dependencies inside the tree of the workspace member in the current
directory. The `--workspace` flag can be used to extend it so that it will
show the package’s reverse dependencies across the entire workspace. The `-p`
flag can be used to display the package’s reverse dependencies only with the
subtree of the package given to `-p`.

**`--prune` *spec***

Prune the given package from the display of the dependency tree.

**`--depth` *depth***

Maximum display depth of the dependency tree. A depth of 1 displays the direct
dependencies, for example.

If the given value is `workspace`, only shows the dependencies that are member
of the current workspace, instead.

**`--no-dedupe`**

Do not de-duplicate repeated dependencies. Usually, when a package has already
displayed its dependencies, further occurrences will not re-display its
dependencies, and will include a `(*)` to indicate it has already been shown.
This flag will cause those duplicates to be repeated.

**`-d`**, **`--duplicates`**

Show only dependencies which come in multiple versions (implies `--invert`).
When used with the `-p` flag, only shows duplicates within the subtree of the
given package.

It can be beneficial for build times and executable sizes to avoid building
that same package multiple times. This flag can help identify the offending
packages. You can then investigate if the package that depends on the
duplicate with the older version can be updated to the newer version so that
only one instance is built.

**`-e` *kinds***, **`--edges` *kinds***

The dependency kinds to display. Takes a comma separated list of values:

- `all` - Show all edge kinds.
- `normal` - Show normal dependencies.
- `build` - Show build dependencies.
- `dev` - Show development dependencies.
- `features` - Show features enabled by each dependency. If this is the only kind given, then it will automatically include the other dependency kinds.
- `no-normal` - Do not include normal dependencies.
- `no-build` - Do not include build dependencies.
- `no-dev` - Do not include development dependencies.
- `no-proc-macro` - Do not include procedural macro dependencies.

The `normal`, `build`, `dev`, and `all` dependency kinds cannot be mixed with
`no-normal`, `no-build`, or `no-dev` dependency kinds.

The default is `normal,build,dev`.

**`--target` *tuple***

Filter dependencies matching the given [target tuple](../../../appendix-glossary/target-and-test-targets.md#target).
The default is the host platform. Use the value `all` to include *all* targets.

Source: [`cargo-tree`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-tree.html#tree-options).
