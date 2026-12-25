# Running Clippy

- Open when starting Clippy from Cargo, checking one workspace member with `-p`, or skipping its path dependencies with `--no-deps`. [Running `cargo clippy` on a package or workspace](running-cargo-clippy.md).
- Open when allowing, warning on or denying a lint with `-A`, `-W` and `-D` flags or `#![allow(clippy::...)]` attributes. [Setting lint levels on the command line and in source code](lint-levels-in-commands-and-source.md).
- Open when a build should fail on any warning, through `CARGO_BUILD_WARNINGS`, `build.warnings` or `-Dwarnings`. [Treating Clippy warnings as errors](treating-warnings-as-errors.md).
- Open when Clippy reports too much or too little and a whole group should be switched, or single lints picked from it. [Enabling or disabling lint groups: `pedantic`, `restriction` and `style`](enabling-or-disabling-lint-groups.md).
- Open when lint suggestions should be written into the source automatically, across all targets. [Applying Clippy's suggestions with `cargo clippy --fix`](applying-suggestions-with-fix.md).
- Open when linting a single file or a project whose build calls `rustc` directly. [Using Clippy without `cargo`: `clippy-driver`](clippy-driver-without-cargo.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
