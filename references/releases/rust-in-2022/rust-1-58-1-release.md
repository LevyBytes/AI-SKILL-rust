# Rust 1.58.1 (2022-01-20)

* Fix race condition in `std::fs::remove_dir_all` ([CVE-2022-21658](https://www.cve.org/CVERecord?id=CVE-2022-21658))
* [Handle captured arguments in the `useless_format` Clippy lint](https://github.com/rust-lang/rust-clippy/pull/8295)
* [Move `non_send_fields_in_send_ty` Clippy lint to nursery](https://github.com/rust-lang/rust-clippy/pull/8075)
* [Fix wrong error message displayed when some imports are missing](https://github.com/rust-lang/rust/pull/91254)
* [Fix rustfmt not formatting generated files from stdin](https://github.com/rust-lang/rust/pull/92912)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
