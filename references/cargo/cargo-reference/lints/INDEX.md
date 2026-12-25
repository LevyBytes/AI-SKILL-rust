# Cargo lints

- Open when setting a level in `[lints.cargo]`, or switching a whole group such as `cargo::pedantic` or `cargo::style`. [Lints of Cargo: configuring Cargo lints and lint groups](configuring-lints-and-groups.md).
- Open when listing every Cargo lint, or checking which ones are active without configuration. [Lints by default level: allowed, warn and deny by default](default-levels.md).
- Open when Cargo warns that a profile applies the hint to every dependency with `package."*"`. [`blanket_hint_mostly_unused`: `hint-mostly-unused` set for all dependencies](blanket-hint-mostly-unused.md).
- Open when removing a redundant README path from a manifest. [`manual_readme`: a `package.readme` value that Cargo would infer](manual-readme.md).
- Open when `workspace.lints` seems to have no effect on a package. [`missing_lints_inheritance`: a member without `lints.workspace = true`](missing-lints-inheritance.md).
- Open when naming an executable, or renaming one that uses underscores or capitals. [`non_kebab_case_bins`: binary names that are not kebab-case](non-kebab-case-bins.md).
- Open when a project wants to enforce hyphens or underscores in its `[features]` keys. [`non_kebab_case_features` and `non_snake_case_features`: one style for feature names](non-kebab-case-and-non-snake-case-features.md).
- Open when a workspace wants every `package.name` to use hyphens, or every one to use underscores. [`non_kebab_case_packages` and `non_snake_case_packages`: one style for package names](non-kebab-case-and-non-snake-case-packages.md).
- Open when the homepage is the same address as the repository or the documentation. [`redundant_homepage`: `package.homepage` repeats another URL field](redundant-homepage.md).
- Open when a manifest is rejected for invisible Unicode characters that change how text is displayed. [`text_direction_codepoint_in_comment` and `text_direction_codepoint_in_literal`](text-direction-codepoint-in-comment-and-literal.md).
- Open when a lint setting has no effect because its name is misspelled. [`unknown_lints`: a name in `[lints.cargo]` that Cargo does not know](unknown-lints.md).
- Open when Cargo reports a listed crate as unused, also where the entry only pins a version or enables a feature of a transitive dependency. [`unused_dependencies`: dependencies that no target uses](unused-dependencies.md).
- Open when `[workspace.dependencies]` or `[workspace.package]` holds something that every package ignores. [`unused_workspace_dependencies` and `unused_workspace_package_fields`: entries no member inherits](unused-workspace-dependencies-and-package-fields.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
