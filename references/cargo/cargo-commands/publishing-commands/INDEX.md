# Cargo publishing commands

- Open when assembling a crate into a `.crate` file, or checking which files it will contain. [`cargo package` command](cargo-package/INDEX.md).
- Open when uploading a crate to a registry, or rehearsing it without uploading. [`cargo publish` command](cargo-publish/INDEX.md).
- Open when giving another person or a team the right to publish and yank a crate, or taking that right away. [`cargo owner` command with `--add`, `--remove`, `--list` and `--token`](cargo-owner-command.md).
- Open when withdrawing a published version, or putting it back. [`cargo yank` command](cargo-yank/INDEX.md).
- Open when giving `cargo owner`, `cargo login` and `cargo logout` an option that means the same for other commands, such as `--registry`, `--color` and `--config`. [Options shared by Cargo commands](../shared-options/INDEX.md).
- Open when saving an API token through a credential provider before publishing, or asking where the token is stored. [`cargo login` command: synopsis, description and examples](cargo-login-command.md).
- Open when deleting a saved token from this machine, or learning that the server still accepts it until it is revoked there. [`cargo logout` command: synopsis, description and examples](cargo-logout-command.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`publishing-commands`](https://doc.rust-lang.org/1.100.1/cargo/commands/publishing-commands.html).
