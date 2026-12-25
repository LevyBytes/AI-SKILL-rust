# `cargo fix`: fix options `--edition`, `--edition-idioms`, `--broken-code`, `--allow-no-vcs`, `--allow-dirty` and `--allow-staged`

**`--broken-code`**

Fix code even if it already has compiler errors. This is useful if `cargo fix`
fails to apply the changes. It will apply the changes and leave the broken
code in the working directory for you to inspect and manually fix.

**`--edition`**

Apply changes that will update the code to the next edition. This will not
update the edition in the `Cargo.toml` manifest, which must be updated
manually after `cargo fix --edition` has finished.

**`--edition-idioms`**

Apply suggestions that will update code to the preferred style for the current
edition.

**`--allow-no-vcs`**

Fix code even if a VCS was not detected.

**`--allow-dirty`**

Fix code even if the working directory has changes (including staged changes).

**`--allow-staged`**

Fix code even if the working directory has staged changes.

Source: [`cargo-fix`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-fix.html#fix-options).
