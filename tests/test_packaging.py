"""What the published wheel contains, which is not what the repository contains.

Both packages find their data by searching upward from their own module, which
works in a checkout and in the browser build because in both of those a parent
directory holds the tree. In an installed wheel there is no such parent: the
search walks out of ``site-packages`` and finds nothing. So the wheel has to
carry ``data/`` and ``assets/`` inside the packages themselves, and it shipped
without them.

Nothing about that fails at build time. It fails on the reader's first
``load()``, which is the worst possible place for it, so the contents of the
distribution are asserted here rather than trusted.
"""

import re
import subprocess
import sys
import tomllib
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
VERSION = re.compile(r"starship_physics_lab-([\d.]+)-py3|/download/v([\d.]+)/|@v([\d.]+)")
"""Every shape a version takes in an install command: the asset, its URL, the tag."""


@pytest.fixture(scope="session")
def wheel(tmp_path_factory: pytest.TempPathFactory) -> zipfile.ZipFile:
    """Build the wheel the release publishes and open it for inspection."""
    out = tmp_path_factory.mktemp("dist")
    built = subprocess.run(
        ["uv", "build", "--wheel", "--out-dir", str(out)],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if built.returncode != 0:
        pytest.fail(f"uv build failed:\n{built.stderr}")
    wheels = list(out.glob("*.whl"))
    assert len(wheels) == 1, f"expected one wheel, got {[w.name for w in wheels]}"
    return zipfile.ZipFile(wheels[0])


@pytest.fixture(scope="session")
def shipped(wheel: zipfile.ZipFile) -> set[str]:
    return set(wheel.namelist())


def test_the_whole_rocket_library_travels_with_the_physics(shipped: set[str]):
    """Adding a YAML file to ``data/`` and not to the wheel breaks ``load()``."""
    missing = [
        yaml.name
        for yaml in sorted((ROOT / "data").glob("*.yaml"))
        if f"rocketry/data/{yaml.name}" not in shipped
    ]
    assert missing == [], f"the wheel does not carry {missing}"


def test_the_mark_travels_with_the_presentation_layer(shipped: set[str]):
    assert "labbook/assets/logo.svg" in shipped


def test_an_installed_package_finds_its_data_where_the_finders_look(shipped: set[str]):
    """The finders start at the package directory, so that is where these land.

    Asserting the paths rather than only the presence of the files: shipped
    somewhere else in the archive, they would satisfy a naive membership check
    and still be invisible to :func:`rocketry.library._find_data_dir`.
    """
    assert "rocketry/data/engines.yaml" in shipped
    assert "labbook/assets/logo.svg" in shipped


def test_launch_examples_load_from_the_wheel_without_a_checkout(wheel, tmp_path: Path):
    wheel.extractall(tmp_path)
    code = (
        f"import sys; sys.path.insert(0, {str(tmp_path)!r}); "
        "from rocketry.library import load; "
        "from labbook.launches import load_examples; "
        "examples = load_examples(load()); "
        "assert len(examples) >= 1; "
        "assert any(item.key == 'spectrum_f2' for item in examples)"
    )
    result = subprocess.run(
        [sys.executable, "-I", "-c", code],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, result.stderr


def test_the_authoring_tooling_stays_out_of_the_reader_s_download(shipped: set[str]):
    """``knowledge`` is for writing the corpus, and no consumer of the wheel needs it."""
    assert not [name for name in shipped if name.startswith("knowledge")]


def test_the_distribution_carries_its_licence(shipped: set[str]):
    """An artifact published without one is all-rights-reserved by default."""
    assert [name for name in shipped if name.endswith((".dist-info/licenses/LICENSE", "/LICENSE"))]


def test_the_readme_installs_the_version_this_repository_builds():
    """An install command carries a version number, and a version number rots.

    It rots into the worst kind of stale instruction: the URL still resolves,
    to an older release, and whoever followed it gets a working install of the
    wrong thing. So the bump is one edit held in two places by this test.
    """
    version = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]
    matches = VERSION.findall((ROOT / "README.md").read_text())
    quoted = {found for match in matches for found in match if found}
    assert quoted, "the README no longer says how to install a published version"
    assert quoted == {version}, f"the README installs {sorted(quoted)}, this builds {version}"
