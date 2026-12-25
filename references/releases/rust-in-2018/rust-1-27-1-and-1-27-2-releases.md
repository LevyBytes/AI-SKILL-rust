# Rust 1.27.1 (2018-07-10) and 1.27.2 (2018-07-20)

## Rust 1.27.1 (2018-07-10)

### Security Notes

- rustdoc would execute plugins in the /tmp/rustdoc/plugins directory
  when running, which enabled executing code as some other user on a
  given machine. This release fixes that vulnerability; you can read
  more about this on the [blog](https://blog.rust-lang.org/2018/07/06/security-advisory-for-rustdoc.html). The associated CVE is [CVE-2018-1000622](https://cve.mitre.org/cgi-bin/cvename.cgi?name=%20CVE-2018-1000622).

  Thank you to Red Hat for responsibly disclosing this vulnerability to us.

### Compatibility Notes

- The borrow checker was fixed to avoid an additional potential unsoundness when using
  match ergonomics: [#51415](https://github.com/rust-lang/rust/issues/51415), [#49534](https://github.com/rust-lang/rust/issues/49534).

## Rust 1.27.2 (2018-07-20)

### Compatibility Notes

- The borrow checker was fixed to avoid potential unsoundness when using
  match ergonomics: [#52213](https://github.com/rust-lang/rust/issues/52213).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
