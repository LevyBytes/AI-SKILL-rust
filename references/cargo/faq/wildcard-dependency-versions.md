# Can libraries use `*` as a version for their dependencies?

**As of January 22nd, 2016, [crates.io](https://crates.io/) rejects all packages (not just libraries)
with wildcard dependency constraints.**

While libraries _can_, strictly speaking, they should not. A version requirement
of `*` says “This will work with every version ever”, which is never going
to be true. Libraries should always specify the range that they do work with,
even if it’s something as general as “every 1.x.y version”.

Source: [`faq`](https://doc.rust-lang.org/1.100.1/cargo/faq.html#can-libraries-use--as-a-version-for-their-dependencies).
