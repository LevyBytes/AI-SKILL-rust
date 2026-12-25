# `cargo package`: package options `--list`, `--no-verify`, `--no-metadata`, `--allow-dirty`, `--exclude-lockfile` and `-p`

## Package Options

**`-l`**, **`--list`**

Print files included in a package without making one.

**`--no-verify`**

Don’t verify the contents by building them.

**`--no-metadata`**

Ignore warnings about a lack of human-usable metadata (such as the description
or the license).

**`--allow-dirty`**

Allow working directories with uncommitted VCS changes to be packaged.

**`--exclude-lockfile`**

Don’t include the lock file when packaging.

This flag is not for general use.
Some tools may expect a lock file to be present (e.g. `cargo install --locked`).
Consider other options before using this.

**`--registry` *registry***

Name of the registry to package for; see `cargo publish --help` for more details
about configuration of registry names. The packages will not be published
to this registry, but if we are packaging multiple inter-dependent crates,
lock-files will be generated under the assumption that dependencies will be
published to this registry.

**`--message-format` *fmt***

Specifies the output message format.
Currently, it only works with `--list` and affects the file listing format.
This is unstable and requires `-Zunstable-options`.
Valid output formats:

- `human` (default): Display in a file-per-line format.
- `json`: Emit machine-readable JSON information about each package. One package per JSON line (Newline delimited JSON).

  ```
  {
    /* The Package ID Spec of the package. */
    "id": "path+file:///home/foo#0.0.0",
    /* Files of this package */
    "files" {
      /* Relative path in the archive file. */
      "Cargo.toml.orig": {
        /* Where the file is from.
           - "generate" for file being generated during packaging
           - "copy" for file being copied from another location.
        */
        "kind": "copy",
        /* For the "copy" kind,
           it is an absolute path to the actual file content.
           For the "generate" kind,
           it is the original file the generated one is based on.
        */
        "path": "/home/foo/Cargo.toml"
      },
      "Cargo.toml": {
        "kind": "generate",
        "path": "/home/foo/Cargo.toml"
      },
      "src/main.rs": {
        "kind": "copy",
        "path": "/home/foo/src/main.rs"
      }
    }
  }
  ```

## Package Selection

**`-p` *spec*…**, **`--package` *spec*…**

Package only the specified packages. See [cargo-pkgid(1)](../../manifest-commands/cargo-pkgid-command.md) for the
SPEC format. This flag may be specified multiple times and supports common Unix
glob patterns like `*`, `?` and `[]`. However, to avoid your shell accidentally
expanding glob patterns before Cargo handles them, you must use single quotes or
double quotes around each pattern.

**`--workspace`**

Package all members in the workspace.

Source: [`cargo-package`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-package.html#package-options).
