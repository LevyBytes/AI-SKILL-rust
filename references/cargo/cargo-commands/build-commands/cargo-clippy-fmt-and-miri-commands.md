# `cargo clippy`, `cargo fmt` and `cargo miri` commands: optional components of the toolchain

## cargo-clippy(1)

### NAME

cargo-clippy --- Checks a package to catch common mistakes and improve your Rust code

### DESCRIPTION

This is an external command distributed with the Rust toolchain as an optional component.
It is not built into Cargo, and may require additional installation.

For information about usage and installation,
see [Clippy Documentation](../../../clippy/lint-categories-and-default-levels.md).

### SEE ALSO

[cargo(1)](../general-commands/cargo-description.md),
[cargo-fix(1)](cargo-fix/cargo-fix-description.md),
cargo-fmt(1),
[Custom subcommands](../../cargo-reference/external-tools/custom-subcommands.md)

## cargo-fmt(1)

### NAME

cargo-fmt --- Formats all bin and lib files of the current crate using rustfmt

### DESCRIPTION

This is an external command distributed with the Rust toolchain as an optional component.
It is not built into Cargo, and may require additional installation.

For information about usage and installation,
see <https://github.com/rust-lang/rustfmt>.

### SEE ALSO

[cargo(1)](../general-commands/cargo-description.md),
[cargo-fix(1)](cargo-fix/cargo-fix-description.md),
cargo-clippy(1),
[Custom subcommands](../../cargo-reference/external-tools/custom-subcommands.md)

## cargo-miri(1)

### NAME

cargo-miri --- Runs binary crates and tests in Miri

### DESCRIPTION

This is an external command distributed with the Rust toolchain as an optional component.
It is not built into Cargo, and may require additional installation.

This command is only available on the [nightly](../../../book/appendix/stability-without-stagnation.md) channel.

For information about usage and installation,
see <https://github.com/rust-lang/miri>.

### SEE ALSO

[cargo(1)](../general-commands/cargo-description.md),
[cargo-run(1)](cargo-run/cargo-run-description.md),
[cargo-test(1)](cargo-test/cargo-test-description.md),
[Custom subcommands](../../cargo-reference/external-tools/custom-subcommands.md)

Source: [`cargo-clippy`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-clippy.html), [`cargo-fmt`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-fmt.html), [`cargo-miri`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-miri.html).
