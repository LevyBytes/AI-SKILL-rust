# `[future-incompat-report]` table: how often the notice appears

The `[future-incompat-report]` table controls setting for [future incompat reporting](../future-incompat-report.md)

## `future-incompat-report.frequency`

* Type: string
* Default: `"always"`
* Environment: `CARGO_FUTURE_INCOMPAT_REPORT_FREQUENCY`

Controls how often we display a notification to the terminal when a future incompat report is available. Possible values:

* `always` (default): Always display a notification when a command (e.g. `cargo build`) produces a future incompat report
* `never`: Never display a notification

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#future-incompat-report).
