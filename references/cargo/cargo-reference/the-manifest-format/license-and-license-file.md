# The `license` and `license-file` fields

The `license` field contains the name of the software license that the package
is released under. The `license-file` field contains the path to a file
containing the text of the license (relative to this `Cargo.toml`).

[crates.io](https://crates.io/) interprets the `license` field as an [SPDX 2.3 license
expression](https://spdx.github.io/spdx-spec/v2.3/SPDX-license-expressions/). The name must be a known license
from the [SPDX license list 3.20](https://github.com/spdx/license-list-data/tree/v3.20). See the [SPDX site](https://spdx.org)
for more information.

SPDX license expressions support AND and OR operators to combine multiple
licenses.[^slash]

```toml
[package]
# ...
license = "MIT OR Apache-2.0"
```

Using `OR` indicates the user may choose either license. Using `AND` indicates
the user must comply with both licenses simultaneously. The `WITH` operator
indicates a license with a special exception. Some examples:

* `MIT OR Apache-2.0`
* `LGPL-2.1-only AND MIT AND BSD-2-Clause`
* `GPL-2.0-or-later WITH Bison-exception-2.2`

If a package is using a nonstandard license, then the `license-file` field may
be specified in lieu of the `license` field.

```toml
[package]
# ...
license-file = "LICENSE.txt"
```

> [!NOTE]
> [crates.io](https://crates.io/) requires either `license` or `license-file` to be set.

[^slash]: Previously multiple licenses could be separated with a `/`, but that usage is deprecated.

Source: [`manifest`](https://doc.rust-lang.org/1.100.1/cargo/reference/manifest.html#the-license-and-license-file-fields).
