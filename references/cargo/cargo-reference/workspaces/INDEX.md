# Workspaces

- Open when setting up a multi-package repository, choosing its root and learning which settings only the root may hold. [Workspaces: the `[workspace]` section with a root package or a virtual manifest](root-package-and-virtual-manifest.md).
- Open when listing packages with globs, leaving a directory out, or choosing what a plain `cargo build` in the root covers. [The `members`, `exclude` and `default-members` fields of a workspace](members-exclude-and-default-members.md).
- Open when all members should share a version, edition, license or other `[package]` keys. [The `package` table of a workspace: fields inherited with `version.workspace = true`](workspace-package.md).
- Open when a dependency should be declared once in the root and used with `workspace = true`. [The `dependencies` table of a workspace: versions shared by all members](workspace-dependencies.md).
- Open when one lint configuration should apply to every package through `lints.workspace = true`. [The `lints` table of a workspace: lint levels shared by all members](workspace-lints.md).
- Open when a tool reads `workspace.metadata` and Cargo should ignore it. [The `metadata` table of a workspace: settings for external tools](workspace-metadata.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
