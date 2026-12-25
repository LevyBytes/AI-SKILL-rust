# `cargo install`: install options `--version`, `--git`, `--path`, `--bin`, `--root`, `--force` and `--list`

**`--vers` *version***, **`--version` *version***

Specify a version to install. This may be a [version
requirement](../../cargo-reference/specifying-dependencies/default-and-caret-version-requirements.md), like `~1.2`, to have Cargo
select the newest version from the given requirement. If the version does not
have a requirement operator (such as `^` or `~`), then it must be in the form
*MAJOR.MINOR.PATCH*, and will install exactly that version; it is *not*
treated as a caret requirement like Cargo dependencies are.

**`--git` *url***

Git URL to install the specified crate from.

**`--branch` *branch***

Branch to use when installing from git.

**`--tag` *tag***

Tag to use when installing from git.

**`--rev` *sha***

Specific commit to use when installing from git.

**`--path` *path***

Filesystem path to local crate to install from.

**`--list`**

List all installed packages and their versions.

**`-n`**, **`--dry-run`**

(unstable) Perform all checks without installing.

**`-f`**, **`--force`**

Force overwriting existing crates or binaries. This can be used if a package
has installed a binary with the same name as another package. This is also
useful if something has changed on the system that you want to rebuild with,
such as a newer version of `rustc`.

**`--no-track`**

By default, Cargo keeps track of the installed packages with a metadata file
stored in the installation root directory. This flag tells Cargo not to use or
create that file. With this flag, Cargo will refuse to overwrite any existing
files unless the `--force` flag is used. This also disables Cargo’s ability to
protect against multiple concurrent invocations of Cargo installing at the
same time.

**`--bin` *name*…**

Install only the specified binary.

**`--bins`**

Install all binaries. This is the default behavior.

**`--example` *name*…**

Install only the specified example.

**`--examples`**

Install all examples.

**`--root` *dir***

Directory to install packages into.

Source: [`cargo-install`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-install.html#install-options).
