# `cargo generate-lockfile --publish-time`: ignoring newer releases

* Original Issue: [#5221](https://github.com/rust-lang/cargo/issues/5221)
* Tracking Issue: [#16271](https://github.com/rust-lang/cargo/issues/16271)

With `cargo generate-lockfile -Zunstable-options --publish-time <time>`,
package resolution will not consider any package newer than the specified time.

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#lockfile-publish-time).
