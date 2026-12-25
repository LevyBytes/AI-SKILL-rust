# Rust 1.29.1 (2018-09-25) and 1.29.2 (2018-10-11)

## Rust 1.29.1 (2018-09-25)

### Security Notes

- The standard library's `str::repeat` function contained an out of bounds write
  caused by an integer overflow. This has been fixed by deterministically
  panicking when an overflow happens.

  Thank you to Scott McMurray for responsibly disclosing this vulnerability to
  us.

## Rust 1.29.2 (2018-10-11)

- [Workaround for an aliasing-related LLVM bug, which caused miscompilation.](https://github.com/rust-lang/rust/pull/54639)
- The `rls-preview` component on the windows-gnu targets has been restored.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
