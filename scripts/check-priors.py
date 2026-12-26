"""Probe the Debug incremental import setting used in telegram-macos #4265."""
import argparse
import subprocess
import tempfile
from pathlib import Path


def run_app(root):
    return subprocess.run(
        ["swift", "run", "--package-path", str(root), "App"],
        check=True, stdout=subprocess.PIPE, text=True
    ).stdout.strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--without-flag", action="store_true")
    control = parser.parse_args().without_flag
    subprocess.run(["swift", "--version"], check=True)
    with tempfile.TemporaryDirectory(prefix="priors-check-") as scratch:
        root = Path(scratch)
        (root / "Package.swift").write_text("""// swift-tools-version: 6.0
import PackageDescription
let package = Package(
    name: "ImportProbe",
    targets: [
        .target(name: "Engine", swiftSettings: [
            .unsafeFlags(["-Xfrontend", "-disable-incremental-imports"],
                         .when(platforms: [.linux, .windows], configuration: .debug))
        ]),
        .executableTarget(name: "App", dependencies: ["Engine"])
    ]
)
""")
        if control:
            manifest = root / "Package.swift"
            text = manifest.read_text()
            start = text.index(", swiftSettings:")
            end = text.index("]),", start) + 1
            manifest.write_text(text[:start] + text[end:])
        engine = root / "Sources/Engine"
        app = root / "Sources/App"
        engine.mkdir(parents=True)
        app.mkdir()
        (app / "Label.swift").write_text(
            "import Engine\nfunc label(_ item: Item) -> String { item.title }\n"
        )
        (app / "main.swift").write_text("import Engine\nprint(label(Item()))\n")

        def write_engine(extra, title):
            (engine / "Item.swift").write_text(
                "public struct Unused {}\npublic struct Item {\n"
                + extra + '    public var title = "' + title + '"\n'
                + "    public init() {}\n}\n"
            )

        write_engine("", "old")
        before = run_app(root)
        original = sorted(root.rglob("App*.priors"))
        candidates = sorted(root.rglob("*.priors"))
        for path in candidates:
            print(path.relative_to(root))
        app_priors = [p for p in candidates if p.parent.name == "App.build"]
        print("App*.priors matches:", len(original))
        print("App.build metadata files:", len(app_priors))
        if not app_priors or not all(p.stat().st_size for p in app_priors):
            raise SystemExit("No nonempty App.build metadata to check")
        unused = any(b"Unused" in p.read_bytes() for p in app_priors)
        print("Unused in App metadata:", unused)
        write_engine("    public var sequence = 5\n", "new")
        try:
            after = run_app(root)
        except subprocess.CalledProcessError as error:
            raise SystemExit(f"Second swift run failed (return code {error.returncode})") from None
        print("Program output:", before, "->", after)
        if (unused and not control) or (before, after) != ("old", "new"):
            raise SystemExit("The metadata or behavior check failed")
        print("Original glob missed App metadata:", not original)


if __name__ == "__main__":
    main()
