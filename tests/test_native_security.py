"""Check security floors against bytes of the real built payloads."""

import importlib.util
import json
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "native_security", ROOT / "scripts/native_security.py"
)
assert spec is not None and spec.loader is not None
native_security = importlib.util.module_from_spec(spec)
spec.loader.exec_module(native_security)


@pytest.mark.packaged
@pytest.mark.parametrize("target", ["linux-amd64", "linux-arm64"])
def test_native_binary_security_floor(target):
    binary = ROOT / "bin" / target / "toolbox"
    metadata = ROOT / ".fs-package.yaml"
    if metadata.exists() and not binary.exists():
        pytest.skip("other architecture is excluded from a target package")
    record = native_security.inspect_binary(binary)
    baseline = json.loads((ROOT / "scripts/native-security-baseline.json").read_text())
    native_security.check_floors(record, baseline)
    provenance = json.loads((ROOT / "toolbox-provenance.json").read_text())["binaries"][target]
    for key in ("go_version", "modules", "module_gaps", "module_replacements", "sha256", "size"):
        assert record[key] == provenance[key]


@pytest.mark.parametrize("version", ["v0.57.0", "v0.58.1-0.20261008181718-2f1f834330b2"])
def test_dependency_downgrades_are_rejected(version):
    record = {
        "go_version": "go1.27.5",
        "modules": {"golang.org/x/crypto": version},
        "module_gaps": [],
    }
    baseline = json.loads((ROOT / "scripts/native-security-baseline.json").read_text())
    with pytest.raises(ValueError, match="module below security floor"):
        native_security.check_floors(record, baseline)


@pytest.mark.parametrize(
    ("module", "old", "fixed"),
    [
        ("cloud.google.com/go/auth", "v0.24.7", "v0.24.8"),
        ("github.com/go-sql-driver/mysql", "v1.10.2", "v1.11.0"),
        ("github.com/golang-jwt/jwt/v5", "v5.3.1", "v5.4.0"),
        ("github.com/googleapis/enterprise-certificate-proxy", "v0.3.25", "v0.3.26"),
        ("cloud.google.com/go/sql", "v0.8.0", "v0.9.0"),
        ("github.com/MicahParks/jwkset", "v0.12.0", "v0.13.0"),
        ("go.opentelemetry.io/proto/otlp", "v1.11.1", "v1.12.0"),
        ("go.opentelemetry.io/proto/slim/otlp", "v1.11.1", "v1.12.0"),
        ("golang.org/x/mod", "v0.43.0", "v0.44.0"),
        ("golang.org/x/net", "v0.63.0", "v0.65.0"),
        ("golang.org/x/sys", "v0.50.0", "v0.51.0"),
        ("golang.org/x/text", "v0.44.0", "v0.45.0"),
        ("google.golang.org/grpc", "v1.85.0", "v1.86.0"),
        (
            "go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc",
            "v0.72.0",
            "v0.73.0",
        ),
        ("go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp", "v0.72.0", "v0.73.0"),
        ("go.opentelemetry.io/contrib/propagators/autoprop", "v0.72.0", "v0.73.0"),
        ("go.opentelemetry.io/contrib/propagators/aws", "v1.47.0", "v1.48.0"),
        ("go.opentelemetry.io/contrib/propagators/b3", "v1.47.0", "v1.48.0"),
        ("go.opentelemetry.io/contrib/propagators/jaeger", "v1.47.0", "v1.48.0"),
        ("go.opentelemetry.io/contrib/propagators/ot", "v1.47.0", "v1.48.0"),
        ("golang.org/x/crypto", "v0.61.0", "v0.62.0"),
        ("cloud.google.com/go/cloudsqlconn", "v1.27.2", "v1.27.3"),
        ("github.com/googleapis/gax-go/v2", "v2.27.0", "v2.27.1"),
        ("go.opentelemetry.io/otel", "v1.47.0", "v1.48.0"),
        ("go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp", "v1.47.0", "v1.48.0"),
        ("go.opentelemetry.io/otel/exporters/otlp/otlptrace", "v1.47.0", "v1.48.0"),
        ("go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp", "v1.47.0", "v1.48.0"),
        ("go.opentelemetry.io/otel/log", "v1.47.0", "v1.48.0"),
        ("go.opentelemetry.io/otel/metric", "v1.47.0", "v1.48.0"),
        ("go.opentelemetry.io/otel/sdk", "v1.47.0", "v1.48.0"),
        ("go.opentelemetry.io/otel/sdk/metric", "v1.47.0", "v1.48.0"),
        ("go.opentelemetry.io/otel/trace", "v1.47.0", "v1.48.0"),
        ("google.golang.org/genai", "v1.83.0", "v1.85.0"),
        ("github.com/gorilla/websocket", "v1.5.3", "v1.5.4-0.20240701034025-d67f41855da4"),
        ("google.golang.org/api", "v0.317.0", "v0.319.0"),
    ],
)
def test_previous_release_dependency_is_rejected(module, old, fixed):
    baseline = json.loads((ROOT / "scripts/native-security-baseline.json").read_text())
    record = {"go_version": "go1.27.5", "modules": {module: old}, "module_gaps": []}

    with pytest.raises(ValueError, match="module below security floor"):
        native_security.check_floors(record, baseline)

    record["modules"][module] = fixed
    native_security.check_floors(record, baseline)


def test_local_replacement_cannot_hide_a_dependency():
    record = {"go_version": "go1.27.5", "modules": {}, "module_gaps": ["unversioned replacement"]}
    baseline = json.loads((ROOT / "scripts/native-security-baseline.json").read_text())
    with pytest.raises(ValueError, match="unversioned native dependencies"):
        native_security.check_floors(record, baseline)


@pytest.mark.parametrize("go_version", ["go1.27.0", "go1.27.1", "go1.27.3", "go1.27.4"])
def test_unreviewed_compiler_branch_is_rejected(go_version):
    baseline = json.loads((ROOT / "scripts/native-security-baseline.json").read_text())
    record = {"go_version": go_version, "modules": {}, "module_gaps": []}
    with pytest.raises(ValueError, match="reviewed compiler"):
        native_security.check_floors(record, baseline)


@pytest.mark.parametrize(
    "path,version,accepted",
    [
        ("example.test/fork", "v99.0.0", False),
        ("golang.org/x/net", "v0.61.0", False),
        ("golang.org/x/net", None, True),
    ],
)
def test_replacement_cannot_bypass_original_dependency_floor(tmp_path, path, version, accepted):
    baseline = json.loads((ROOT / "scripts/native-security-baseline.json").read_text())
    if version is None:
        version = baseline["modules"][path]
    import struct

    text = (
        "dep\tgolang.org/x/net\tv0.61.0\th1:old\n=>\t"
        + path
        + "\t"
        + version
        + "\th1:replacement\n"
    )
    framed = native_security.START + text.encode() + native_security.END
    compiler = b"go1.27.5"
    blob = native_security.MAGIC + bytes([8, 2]) + bytes(16)
    blob += bytes([len(compiler)]) + compiler + bytes([len(framed)]) + framed
    payload = bytearray(256)
    payload[:16] = b"\x7fELF\x02\x01\x01" + bytes(9)
    struct.pack_into("<HHIQQQIHHHHHH", payload, 16, 2, 62, 1, 0, 64, 128, 0, 64, 56, 1, 64, 2, 0)
    struct.pack_into("<IIQQQQQQ", payload, 64, 1, 6, 256, 4096, 4096, len(blob), len(blob), 16)
    struct.pack_into("<IIQQQQIIQQ", payload, 192, 0, 1, 3, 4096, 256, len(blob), 0, 0, 16, 0)
    binary = tmp_path / "toolbox"
    binary.write_bytes(bytes(payload) + blob)
    record = native_security.inspect_binary(binary)
    if accepted:
        native_security.check_floors(record, baseline)
    else:
        with pytest.raises(ValueError):
            native_security.check_floors(record, baseline)


@pytest.mark.parametrize("target", ["linux-amd64", "linux-arm64"])
def test_packager_rejects_hash_consistent_old_payload(tmp_path, target, monkeypatch):
    # Use a real archived payload when running the regression against a chosen root.
    import os
    import shutil

    from test_native_build_contract import commit_fixture_source, load_script, native_fixture

    old_root = os.environ.get("FS_OLD_NATIVE_ROOT")
    if not old_root:
        pytest.skip("requires a verified previous release's native payload")
    fixture = native_fixture(tmp_path, monkeypatch)
    commit_fixture_source(fixture)
    binary = fixture / "bin" / target / "toolbox"
    shutil.copy2(Path(old_root) / "bin" / target / "toolbox", binary)
    record = native_security.inspect_binary(binary)
    record["path"] = f"bin/{target}/toolbox"
    provenance = json.loads((fixture / "toolbox-provenance.json").read_text())
    provenance["binaries"][target] = record
    (fixture / "toolbox-provenance.json").write_text(json.dumps(provenance))

    with pytest.raises(ValueError, match="reviewed native manifest"):
        load_script("package_extension").package_extension(fixture, target, tmp_path / "out")
