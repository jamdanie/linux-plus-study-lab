# Which packages does the change add?

These package names are fictional. An arrow means the package at its tail requires the package at its head. All versions are compatible. Only common-data is installed.

```mermaid
flowchart TD
  A[Rack viewer] --> B[Sensor reader]
  A --> C[Chart renderer]
  B --> D[Common data]
  C --> D
```

You request rack-viewer. Count each missing package once. Then replay with chart-renderer already installed alongside common-data. How many packages would each transaction add?

<details><summary>Check both rounds</summary>

Round one adds three: rack-viewer, sensor-reader and chart-renderer. Both paths reach common-data, which is already present. Round two adds two: rack-viewer and sensor-reader. A dependency edge describes a requirement, while an installation action depends on the current state.

</details>

For a real example, open [Debian’s coreutils package page](https://packages.debian.org/stable/coreutils). Pick one entry marked as a dependency and follow it to its package page. Record the selected distribution and architecture where applicable. Use your local package database to establish whether that package is installed on your VM.
