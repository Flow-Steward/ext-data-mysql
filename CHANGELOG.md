# Changelog

## 1.3.28

- Update the Go module lock for `github.com/cenkalti/backoff/v7` v7.1.5.
- Rebuild the Linux AMD64 and ARM64 extension archives.

## 1.3.27

- Update the Go module lock for `cloud.google.com/go/cloudsqlconn` v1.27.4.
- Rebuild the Linux AMD64 and ARM64 extension archives.

## 1.3.26

- Update the Go module lock for `cloud.google.com/go/secretmanager` v1.26.0, `github.com/cenkalti/backoff/v7` v7.1.0.
- Rebuild the Linux AMD64 and ARM64 extension archives.

## 1.3.25

- Build from MCP Toolbox v1.21.0 and preserve the reviewed connector patches and approved profiles.
- Update the Go module lock for `github.com/gabriel-vasile/mimetype` v1.4.17, `github.com/grpc-ecosystem/grpc-gateway/v2` v2.35.0, `google.golang.org/genai` v1.85.0.

## 1.3.24

- Update the reviewed Go module lock for `cloud.google.com/go/auth` v0.24.8, `cloud.google.com/go/cloudsqlconn` v1.27.3, `cloud.google.com/go/monitoring` v1.33.0, `cloud.google.com/go/sql` v0.9.0, `cloud.google.com/go/trace` v1.19.0, `golang.org/x/crypto` v0.62.0, `google.golang.org/genai` v1.83.0.
- Rebuild the Linux AMD64 and ARM64 extension archives with the pinned Go toolchain.

## 1.3.23 - 2026-12-15

- Rebuild both Linux native payloads from MCP Toolbox v1.20.0 with the checksum-verified Go 1.27.5 SDK.
- Refresh the reviewed dependency pins for Go networking and crypto, OpenTelemetry protobufs, Google Cloud, and JWK handling.

## 1.3.22 - 2026-12-05

- Rebuild both Linux native payloads with OpenTelemetry contrib instrumentation and propagator updates and golang.org/x/crypto v0.60.0.

## 1.3.21 - 2026-12-04

- Rebuild both Linux native payloads from pinned MCP Toolbox v1.19.0 with the approved profiles and driver bindings.
- Update the reviewed Cloud SQL Connector, Google API extensions, Google Gen AI, and OpenTelemetry module pins.

## 1.3.20 - 2026-12-02

- Rebuild both Linux native payloads with github.com/googleapis/enterprise-certificate-proxy v0.3.26.

## 1.3.19 - 2026-12-01

- Rebuild both Linux native payloads with github.com/golang-jwt/jwt/v5 v5.4.0 for stricter JWT parsing and claims validation.

## 1.3.18 - 2026-11-30

- Rebuild both Linux native payloads with github.com/go-sql-driver/mysql v1.11.0 for updated authentication and server packet validation.
- The bundled driver now supports MySQL 8.0 and later and MariaDB 10.11 and later.

## 1.3.17 - 2026-11-26

- Rebuild both Linux native payloads with the Gorilla WebSocket fix for GHSA-w67g-5rqw-f597.
- Update the locked Google Cloud Auth and Google API modules to v0.24.5 and v0.317.0.

## 1.3.16 - 2026-11-24

- Update the pinned Toolbox source to v1.18.0 and refresh the reviewed Linux AMD64 and ARM64 dependency locks.
- Update Cloud SQL Connector, Spanner, LZ4 and the OpenTelemetry Auto SDK in the build graph.
- Retain the approved database profiles and the Flow Steward driver-binding contract.
- Update release-validation PyYAML to 6.0.4.

## 1.3.15

- Refresh the locked Go dependency graph and rebuild the Linux AMD64 and ARM64 Toolbox payloads.

## 1.3.14

- Validate Dataset functions against the supported MySQL and MariaDB dialects.
- Bind release packages to the reviewed source and native artifact identities, and bound verifier input reads.

## 1.3.13

- Strengthen saved Dataset query validation against selected tables and columns. Schema discovery now lists tables in the configured database.

## 1.3.12

- Rebuild Linux AMD64 and ARM64 native payloads with github.com/go-sql-driver/mysql v1.10.2 to include its handshake, interpolation and connection cleanup fixes.
- Preserve pinned Toolbox v1.17.0, verified Go 1.27.4, existing dependency pins, bound SQL parameters, approved profiles and Support page.
- Verify malformed greetings and MySQL charset compatibility against both packaged architectures; run focused upstream driver regressions during the hosted build.

## 1.3.11

- Rebuild Linux AMD64 and ARM64 native payloads with grpc-gateway v2.34.0 and its required YAML v4 and Go tooling module updates.
- Preserve pinned Toolbox v1.17.0, verified Go 1.27.4, database safety controls and approved profiles.

## 1.3.10

### Added

- Added a Support tab with links for reporting a problem, asking a question or requesting a feature in this extension's GitHub repository, and what to include in a report.

## 1.3.9

- Rebuild Linux AMD64 and ARM64 native payloads with google.golang.org/api v0.315.0 on the pinned Toolbox v1.17.0 and verified Go 1.27.4 baseline.
- Preserve the other selected dependency versions, connector controls and approved profiles; reject the superseded Google API module during package verification.


## 1.3.8

- Rebuild native Linux payloads from official Toolbox v1.17.0 with the reviewed dependency security updates and Go 1.27.4.
- Build native artifacts in CI and generate checksums and provenance from the resulting binaries.

## 1.3.7

- Clarify workflow action names, descriptions and field help; add setup and input examples. Existing action IDs, input schemas and runtime behavior are preserved. Move the unchanged test launcher under tests/ so installer runtime checks accept the package.


## 1.3.4

- Rebuild with checksum-verified official Go 1.27.4 SDK security fixes. The pinned Go 1.27.3 image supplies only the bootstrap environment; Toolbox source, all 106 module pins and safety patches remain unchanged.

## 1.3.3

- Upgrade pinned Toolbox to v1.16.0, Go 1.27.3 and the reviewed dependency baseline. Port bound SQL and native safety checks to current driver interfaces while retaining approved connection profiles.

## 1.3.2

- Rebuild pinned Toolbox v1.3.0 with Go 1.26.10 and security dependency floors, preserving database safety patches and host behavior.

## 1.3.1

- Use official database brand artwork with recorded source attribution.


## 1.3.0

- Publish MySQL & MariaDB as an independent extension and repository.
- Preserve installed IDs, native binaries and read/write behavior.
- Narrow settings, runtime profiles and user-facing pages to this database.
