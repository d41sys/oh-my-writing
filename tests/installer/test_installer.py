"""Tests for bin/oh-my-writing.mjs (the npx installer).

Every run uses a temp HOME; the real HOME is never touched.
Run: python -m pytest tests/installer -q
"""

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
CLI = REPO / "bin" / "oh-my-writing.mjs"
SKILLS = sorted(p.name for p in (REPO / "skills").iterdir() if (p / "SKILL.md").exists())

pytestmark = pytest.mark.skipif(shutil.which("node") is None, reason="node is not installed")


@pytest.fixture
def home(tmp_path):
    h = tmp_path / "home"
    h.mkdir()
    return h


def run(home, *args):
    env = {**os.environ, "HOME": str(home), "USERPROFILE": str(home)}
    return subprocess.run(
        ["node", str(CLI), *args], env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=120
    )


def tree(home):
    """Snapshot of every path under home with its kind and link target."""
    out = {}
    for p in sorted(home.rglob("*")):
        rel = p.relative_to(home).as_posix()
        out[rel] = ("link", os.readlink(p)) if p.is_symlink() else ("dir",) if p.is_dir() else ("file", p.stat().st_size)
    return out


def make_foreign(home):
    foreign = home / ".claude" / "skills" / "author-voice"
    foreign.mkdir(parents=True)
    (foreign / "SKILL.md").write_text("mine\n")
    return foreign


def test_fresh_install_links_every_skill_per_host(home):
    r = run(home, "install", "--yes")
    assert r.returncode == 0, r.stderr
    store = home / ".oh-my-writing" / "skills"
    for host_dir in (home / ".agents" / "skills", home / ".claude" / "skills"):
        links = [p for p in host_dir.iterdir() if p.is_symlink()]
        assert sorted(p.name for p in links) == SKILLS
        for p in links:
            assert Path(os.readlink(p)) == store / p.name
            assert (p / "SKILL.md").exists()
    assert (home / ".oh-my-writing" / "VERSION").read_text().strip() == json.loads((REPO / "package.json").read_text())["version"]
    assert (home / ".oh-my-writing" / "manifest.json").exists()
    assert "Verify" in r.stdout


def test_default_command_is_install(home):
    assert run(home, "--yes").returncode == 0
    assert (home / ".agents" / "skills" / SKILLS[0]).is_symlink()


def test_store_copy_excludes_junk(home):
    assert run(home, "install", "--yes").returncode == 0
    store = home / ".oh-my-writing" / "skills"
    names = {p.name for p in store.rglob("*")}
    assert not names & {"__pycache__", ".DS_Store", "tests"}


def test_hosts_flag_limits_dirs(home):
    assert run(home, "install", "--yes", "--hosts", "claude").returncode == 0
    assert len(list((home / ".claude" / "skills").iterdir())) == len(SKILLS)
    assert not (home / ".agents").exists()
    assert run(home, "install", "--yes", "--hosts=codex").returncode == 0
    assert len(list((home / ".agents" / "skills").iterdir())) == len(SKILLS)


def test_copy_mode_makes_real_folders(home):
    assert run(home, "install", "--yes", "--copy").returncode == 0
    for host_dir in (home / ".agents" / "skills", home / ".claude" / "skills"):
        for name in SKILLS:
            p = host_dir / name
            assert p.is_dir() and not p.is_symlink() and (p / "SKILL.md").exists()
    assert run(home, "uninstall", "--yes").returncode == 0
    assert not (home / ".agents" / "skills" / SKILLS[0]).exists()


def test_foreign_folder_blocks_install_without_force(home):
    foreign = home / ".claude" / "skills" / "author-voice"
    foreign.mkdir(parents=True)
    (foreign / "SKILL.md").write_text("mine\n")
    before = tree(home)
    r = run(home, "install", "--yes")
    assert r.returncode == 1
    assert "author-voice" in r.stderr and "--force" in r.stderr
    assert tree(home) == before  # nothing changed, not even the store


def test_force_backs_up_foreign_folder_and_replaces(home):
    foreign = home / ".claude" / "skills" / "author-voice"
    foreign.mkdir(parents=True)
    (foreign / "SKILL.md").write_text("mine\n")
    r = run(home, "install", "--yes", "--force")
    assert r.returncode == 0, r.stderr
    assert foreign.is_symlink()
    (backup,) = list((home / ".oh-my-writing" / "backup").iterdir())
    assert (backup / "claude-skills" / "author-voice" / "SKILL.md").read_text() == "mine\n"


def test_uninstall_removes_only_own_entries(home):
    other = home / ".claude" / "skills" / "someone-elses-skill"
    other.mkdir(parents=True)
    (other / "SKILL.md").write_text("keep\n")
    assert run(home, "install", "--yes").returncode == 0
    # user swaps one of our links for their own folder: uninstall must leave it
    swapped = home / ".agents" / "skills" / "post-writing"
    swapped.unlink()
    swapped.mkdir()
    (swapped / "SKILL.md").write_text("user replaced\n")
    r = run(home, "uninstall", "--yes")
    assert r.returncode == 0, r.stderr
    assert (other / "SKILL.md").read_text() == "keep\n"
    assert (swapped / "SKILL.md").read_text() == "user replaced\n"
    assert [p.name for p in (home / ".agents" / "skills").iterdir()] == ["post-writing"]
    assert [p.name for p in (home / ".claude" / "skills").iterdir()] == ["someone-elses-skill"]
    assert not (home / ".oh-my-writing" / "manifest.json").exists()
    assert not (home / ".oh-my-writing" / "skills").exists()


def test_uninstall_restore_brings_backed_up_folder_back(home):
    foreign = make_foreign(home)
    assert run(home, "install", "--yes", "--force").returncode == 0
    r = run(home, "uninstall", "--restore", "--yes")
    assert r.returncode == 0, r.stderr
    assert not foreign.is_symlink() and (foreign / "SKILL.md").read_text() == "mine\n"
    assert not (home / ".oh-my-writing").exists()
    assert not list((home / ".agents" / "skills").iterdir())


def test_uninstall_without_restore_keeps_backup(home):
    foreign = make_foreign(home)
    assert run(home, "install", "--yes", "--force").returncode == 0
    assert run(home, "uninstall", "--yes").returncode == 0
    assert not foreign.exists()
    assert len(list((home / ".oh-my-writing" / "backup").iterdir())) == 1


def test_dry_run_changes_nothing(home):
    make_foreign(home)
    before = tree(home)
    r = run(home, "install", "--dry-run", "--yes", "--force")
    assert r.returncode == 0, r.stderr
    assert "dry run" in r.stdout.lower()
    assert tree(home) == before
    assert not (home / ".oh-my-writing").exists()
    # uninstall dry run after a real install changes nothing either
    assert run(home, "install", "--yes", "--force").returncode == 0
    before = tree(home)
    r = run(home, "uninstall", "--restore", "--dry-run")
    assert r.returncode == 0, r.stderr
    assert tree(home) == before


def test_doctor_reports_broken_link(home):
    assert run(home, "install", "--yes").returncode == 0
    ok = run(home, "doctor")
    assert ok.returncode == 0, ok.stdout
    shutil.rmtree(home / ".oh-my-writing" / "skills" / "post-writing")
    r = run(home, "doctor")
    assert r.returncode == 1
    assert "Broken link" in r.stdout and "post-writing" in r.stdout
    assert "BROKEN" in run(home, "list").stdout


def test_doctor_warns_on_plugin_cache_duplicate(home):
    assert run(home, "install", "--yes").returncode == 0
    dup = home / ".claude" / "plugins" / "cache" / "mkt" / "oh-my-writing" / "2.0.0" / "skills" / "author-voice"
    dup.mkdir(parents=True)
    (dup / "SKILL.md").write_text("dup\n")
    r = run(home, "doctor")
    assert r.returncode == 0
    assert "Duplicate skill author-voice" in r.stdout


def test_list_shows_hosts(home):
    assert run(home, "install", "--yes", "--hosts", "claude").returncode == 0
    r = run(home, "list")
    assert r.returncode == 0
    row = next(line for line in r.stdout.splitlines() if line.startswith("author-voice"))
    cols = row.split()
    assert cols[1:] == ["yes", "-", "yes"]  # claude, codex, omp


def test_reinstall_is_idempotent(home):
    assert run(home, "install", "--yes").returncode == 0
    before = tree(home)
    assert run(home, "install", "--yes").returncode == 0
    assert tree(home) == before


def test_with_diagram_design_without_git_warns_not_fails(home, tmp_path):
    node = shutil.which("node")
    bindir = tmp_path / "bin"
    bindir.mkdir()
    (bindir / "node").symlink_to(node)
    env = {**os.environ, "HOME": str(home), "PATH": str(bindir)}
    r = subprocess.run(
        [str(bindir / "node"), str(CLI), "install", "--yes", "--with-diagram-design"],
        env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=120,
    )
    assert r.returncode == 0, r.stderr
    assert "git not found" in r.stdout
    assert "git clone of diagram-design failed" not in r.stdout
    assert r.stdout.count("warning:") == 1
    assert f"{len(SKILLS)} linked" in r.stdout
    assert not (home / ".agents" / "skills" / "diagram-design").exists()
    assert len(list((home / ".agents" / "skills").iterdir())) == len(SKILLS)
    # re-running keeps exact count and still warns once
    r2 = subprocess.run(
        [str(bindir / "node"), str(CLI), "install", "--yes", "--with-diagram-design"],
        env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=120,
    )
    assert r2.returncode == 0, r2.stderr
    assert r2.stdout.count("warning:") == 1
    assert f"{len(SKILLS)} already linked" in r2.stdout


def test_unknown_flag_is_usage_error(home):
    r = run(home, "install", "--nope")
    assert r.returncode == 2
    assert "unknown flag" in r.stderr


def test_with_diagram_design_clones_and_links(home, tmp_path):
    fake = tmp_path / "fakebin"
    fake.mkdir()
    git = fake / "git"
    git.write_text(
        '#!/bin/sh\n'
        '[ "$1" = "--version" ] && exit 0\n'
        'for last; do :; done\n'
        'mkdir -p "$last/skills/diagram-design" && echo "# fake" > "$last/skills/diagram-design/SKILL.md"\n'
        'echo "$@" > "$last/.args"\n'
    )
    git.chmod(0o755)
    env = {**os.environ, "HOME": str(home), "PATH": f"{fake}{os.pathsep}{os.environ['PATH']}"}
    r = subprocess.run(
        ["node", str(CLI), "install", "--yes", "--with-diagram-design"],
        env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=120,
    )
    assert r.returncode == 0, r.stderr
    clone = home / ".oh-my-writing" / "diagram-design"
    assert "https://github.com/cathrynlavery/diagram-design" in (clone / ".args").read_text()
    for host_dir in (home / ".agents" / "skills", home / ".claude" / "skills"):
        link = host_dir / "diagram-design"
        assert link.is_symlink() and Path(os.readlink(link)) == clone / "skills" / "diagram-design"
    r = subprocess.run(["node", str(CLI), "uninstall", "--yes"], env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    assert r.returncode == 0
    assert not (home / ".agents" / "skills" / "diagram-design").exists()
    assert clone.exists()  # the clone is left for the user to delete


def test_upgrade_prunes_removed_skills_and_keeps_diagram_and_user_files(home):
    assert run(home, "install", "--yes").returncode == 0
    store = home / ".oh-my-writing" / "skills"
    manifest_path = home / ".oh-my-writing" / "manifest.json"
    manifest = json.loads(manifest_path.read_text())

    # Seed a removed skill in store + both hosts, a user-replaced removed skill, an active diagram-design, and an unmanaged folder.
    old_store = store / "academic-writing"
    old_store.mkdir()
    (old_store / "SKILL.md").write_text("# old\n")
    for key, host_dir in (("claude", home / ".claude" / "skills"), ("agents", home / ".agents" / "skills")):
        link = host_dir / "academic-writing"
        link.symlink_to(old_store)
        manifest["entries"].append({"path": str(link), "kind": "link", "skill": "academic-writing", "host": key, "target": str(old_store)})

    replaced = home / ".claude" / "skills" / "old-replaced"
    replaced.mkdir()
    (replaced / "SKILL.md").write_text("user owns this\n")
    manifest["entries"].append({
        "path": str(replaced), "kind": "link", "skill": "old-replaced", "host": "claude",
        "target": str(store / "old-replaced"),
    })

    diag_target = home / ".oh-my-writing" / "diagram-design" / "skills" / "diagram-design"
    diag_target.mkdir(parents=True)
    (diag_target / "SKILL.md").write_text("# diag\n")
    diag_link = home / ".claude" / "skills" / "diagram-design"
    diag_link.symlink_to(diag_target)
    manifest["entries"].append({"path": str(diag_link), "kind": "link", "skill": "diagram-design", "host": "claude", "target": str(diag_target)})

    unmanaged = home / ".claude" / "skills" / "my-custom"
    unmanaged.mkdir()
    (unmanaged / "SKILL.md").write_text("custom\n")

    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    # Dry run reports pruning and changes nothing
    before = tree(home)
    dry = run(home, "install", "--dry-run", "--yes")
    assert dry.returncode == 0, dry.stderr
    assert "academic-writing" in dry.stdout and "to prune" in dry.stdout
    assert tree(home) == before

    # Host-scoped upgrade prunes only claude and keeps store while agents still references it
    r1 = run(home, "install", "--yes", "--hosts", "claude")
    assert r1.returncode == 0, r1.stderr
    assert not (home / ".claude" / "skills" / "academic-writing").exists()
    assert (home / ".agents" / "skills" / "academic-writing").is_symlink()
    assert old_store.exists()

    # Full upgrade finishes pruning agents + store, keeping diagram-design and user folders
    r2 = run(home, "install", "--yes")
    assert r2.returncode == 0, r2.stderr
    assert "1 pruned" in r2.stdout
    assert not (home / ".agents" / "skills" / "academic-writing").exists()
    assert not old_store.exists()
    assert diag_link.is_symlink() and Path(os.readlink(diag_link)) == diag_target
    assert (unmanaged / "SKILL.md").read_text() == "custom\n"
    assert (replaced / "SKILL.md").read_text() == "user owns this\n"
    updated = json.loads(manifest_path.read_text())
    skills_in_manifest = {e["skill"] for e in updated["entries"]}
    assert "academic-writing" not in skills_in_manifest
    assert "old-replaced" not in skills_in_manifest
    assert "diagram-design" in skills_in_manifest


def test_uninstall_hosts_scopes_removal_and_keeps_store_until_empty(home):
    assert run(home, "install", "--yes").returncode == 0
    r1 = run(home, "uninstall", "--yes", "--hosts", "claude")
    assert r1.returncode == 0, r1.stderr
    assert not list((home / ".claude" / "skills").iterdir())
    assert sorted(p.name for p in (home / ".agents" / "skills").iterdir()) == SKILLS
    assert (home / ".oh-my-writing" / "skills").is_dir()
    assert (home / ".oh-my-writing" / "VERSION").exists()
    manifest = json.loads((home / ".oh-my-writing" / "manifest.json").read_text())
    assert {e["host"] for e in manifest["entries"]} == {"agents"}
    assert run(home, "doctor").returncode == 0

    # Repeating uninstall for an already-removed host is a safe no-op
    r_noop = run(home, "uninstall", "--yes", "--hosts", "claude")
    assert r_noop.returncode == 0
    assert (home / ".oh-my-writing" / "skills").is_dir()
    assert len(list((home / ".agents" / "skills").iterdir())) == len(SKILLS)

    # Removing the final remaining host deletes the shared store and manifest
    r2 = run(home, "uninstall", "--yes", "--hosts", "codex")
    assert r2.returncode == 0, r2.stderr
    assert not list((home / ".agents" / "skills").iterdir())
    assert not (home / ".oh-my-writing" / "skills").exists()
    assert not (home / ".oh-my-writing" / "manifest.json").exists()
    assert not (home / ".oh-my-writing" / "VERSION").exists()


def test_uninstall_hosts_restore_scopes_backups(home):
    claude_foreign = home / ".claude" / "skills" / "author-voice"
    claude_foreign.mkdir(parents=True)
    (claude_foreign / "SKILL.md").write_text("mine claude\n")
    agents_foreign = home / ".agents" / "skills" / "author-voice"
    agents_foreign.mkdir(parents=True)
    (agents_foreign / "SKILL.md").write_text("mine agents\n")

    assert run(home, "install", "--yes", "--force").returncode == 0
    assert run(home, "uninstall", "--yes", "--hosts", "claude", "--restore").returncode == 0
    assert not claude_foreign.is_symlink() and (claude_foreign / "SKILL.md").read_text() == "mine claude\n"
    assert agents_foreign.is_symlink()

    assert run(home, "uninstall", "--yes", "--hosts", "codex", "--restore").returncode == 0
    assert not agents_foreign.is_symlink() and (agents_foreign / "SKILL.md").read_text() == "mine agents\n"
    assert not (home / ".oh-my-writing").exists()


def test_foreign_symlink_requires_force_and_restores(home, tmp_path):
    ext = tmp_path / "external-skill"
    ext.mkdir()
    (ext / "SKILL.md").write_text("external\n")
    foreign_link = home / ".claude" / "skills" / "author-voice"
    foreign_link.parent.mkdir(parents=True)
    foreign_link.symlink_to(ext)

    before = tree(home)
    blocked = run(home, "install", "--yes")
    assert blocked.returncode == 1
    assert "author-voice" in blocked.stderr and "--force" in blocked.stderr
    assert tree(home) == before

    forced = run(home, "install", "--yes", "--force")
    assert forced.returncode == 0, forced.stderr
    assert foreign_link.is_symlink()
    assert Path(os.readlink(foreign_link)) == home / ".oh-my-writing" / "skills" / "author-voice"

    restored = run(home, "uninstall", "--restore", "--yes")
    assert restored.returncode == 0, restored.stderr
    assert foreign_link.is_symlink() and Path(os.readlink(foreign_link)) == ext


def test_partial_install_failure_does_not_stamp_version(home):
    # Fresh install fails midway when ~/.agents/skills is a regular file after ~/.claude/skills succeeds
    (home / ".agents").mkdir(parents=True)
    (home / ".agents" / "skills").write_text("blocker\n")

    r = run(home, "install", "--yes")
    assert r.returncode == 1
    manifest_path = home / ".oh-my-writing" / "manifest.json"
    assert manifest_path.exists()
    manifest = json.loads(manifest_path.read_text())
    assert manifest["version"] is None
    assert len(manifest["entries"]) == len(SKILLS)
    assert not (home / ".oh-my-writing" / "VERSION").exists()
    # Partial entries can still be rolled back cleanly via uninstall
    assert run(home, "uninstall", "--yes").returncode == 0
    assert not list((home / ".claude" / "skills").iterdir())

    # Upgrade failure preserves previous installed version
    (home / ".agents" / "skills").unlink()
    assert run(home, "install", "--yes", "--hosts", "claude").returncode == 0
    m = json.loads(manifest_path.read_text())
    m["version"] = "1.0.0"
    manifest_path.write_text(json.dumps(m, indent=2) + "\n")
    (home / ".oh-my-writing" / "VERSION").write_text("1.0.0\n")
    (home / ".agents" / "skills").write_text("blocker\n")

    r2 = run(home, "install", "--yes")
    assert r2.returncode == 1
    assert json.loads(manifest_path.read_text())["version"] == "1.0.0"
    assert (home / ".oh-my-writing" / "VERSION").read_text().strip() == "1.0.0"


def test_doctor_warns_on_omp_dual_folder_duplicates(home):
    assert run(home, "install", "--yes").returncode == 0
    r = run(home, "doctor")
    assert r.returncode == 0
    assert "omp scans both" in r.stdout and "--hosts" in r.stdout

    assert run(home, "uninstall", "--yes", "--hosts", "claude").returncode == 0
    r2 = run(home, "doctor")
    assert r2.returncode == 0
    assert "omp scans both" not in r2.stdout


def test_installed_technical_docs_retains_cc_by_sa_license(home):
    assert run(home, "install", "--yes").returncode == 0
    lic = home / ".oh-my-writing" / "skills" / "technical-docs" / "LICENSE"
    assert lic.exists()
    text = lic.read_text()
    assert "https://creativecommons.org/licenses/by-sa/4.0/legalcode" in text
    assert "https://diataxis.fr/" in text


def test_crafted_manifest_traversal_cannot_delete_outside_managed_dirs(home):
    assert run(home, "install", "--yes").returncode == 0
    store = home / ".oh-my-writing" / "skills"
    manifest_path = home / ".oh-my-writing" / "manifest.json"

    victim = home / "victim"
    victim.mkdir()
    (victim / "keep.txt").write_text("do not delete victim\n")

    victim_via_path = home / "victim-via-path"
    victim_via_path.mkdir()
    (victim_via_path / "keep.txt").write_text("do not delete via path\n")

    victim_no_host = home / "victim-no-host"
    victim_no_host.mkdir()
    (victim_no_host / "keep.txt").write_text("do not delete no host\n")

    diagram = home / ".oh-my-writing" / "diagram-design"
    (diagram / "skills" / "diagram-design").mkdir(parents=True)
    (diagram / "skills" / "diagram-design" / "SKILL.md").write_text("# diagram\n")

    crafted_entries = [
        {
            "path": str(home / ".claude" / "skills" / "stale-parent"),
            "kind": "link",
            "skill": "../../victim",
            "host": "claude",
            "target": str(store / "../../victim"),
        },
        {
            "path": str(home / ".claude" / "skills" / "stale-dot"),
            "kind": "link",
            "skill": ".",
            "host": "claude",
            "target": str(store),
        },
        {
            "path": str(home / ".claude" / "skills" / "stale-diagram"),
            "kind": "link",
            "skill": "../diagram-design",
            "host": "claude",
            "target": str(diagram),
        },
        {
            "path": str(home / ".claude" / "skills" / "stale-undefined"),
            "kind": "link",
            "host": "claude",
            "target": str(store / "stale-undefined"),
        },
        {
            "path": str(home / ".claude" / "skills" / ".." / ".." / "victim-via-path"),
            "kind": "copy",
            "skill": "victim-via-path",
            "host": "claude",
            "target": str(store / "victim-via-path"),
        },
        {
            "path": str(home / ".claude" / "skills" / ".." / ".." / "victim-no-host"),
            "kind": "copy",
            "skill": "victim-no-host",
            "target": str(store / "victim-no-host"),
        },
    ]

    def inject_crafted():
        m = json.loads(manifest_path.read_text())
        m["entries"].extend(crafted_entries)
        manifest_path.write_text(json.dumps(m, indent=2) + "\n")

    def assert_victims_intact():
        assert (victim / "keep.txt").read_text() == "do not delete victim\n"
        assert (victim_via_path / "keep.txt").read_text() == "do not delete via path\n"
        assert (victim_no_host / "keep.txt").read_text() == "do not delete no host\n"
        assert (diagram / "skills" / "diagram-design" / "SKILL.md").read_text() == "# diagram\n"

    # Install (pruning path) must not crash or delete anything outside managed dirs
    inject_crafted()
    r_install = run(home, "install", "--yes")
    assert r_install.returncode == 0, r_install.stderr
    assert "warning:" in r_install.stdout
    assert_victims_intact()
    assert sorted(p.name for p in store.iterdir()) == SKILLS
    assert run(home, "list").returncode == 0
    assert run(home, "doctor").returncode == 0

    # Host-scoped uninstall must not touch victims
    inject_crafted()
    r_scoped = run(home, "uninstall", "--yes", "--hosts", "claude")
    assert r_scoped.returncode == 0, r_scoped.stderr
    assert "warning:" in r_scoped.stdout
    assert_victims_intact()
    assert sorted(p.name for p in store.iterdir()) == SKILLS

    # Full uninstall (no --hosts) must not touch victims either
    inject_crafted()
    r_full = run(home, "uninstall", "--yes")
    assert r_full.returncode == 0, r_full.stderr
    assert "warning:" in r_full.stdout
    assert_victims_intact()


def test_restore_backups_ignores_paths_outside_managed_host_dirs(home):
    assert run(home, "install", "--yes").returncode == 0
    bdir = home / ".oh-my-writing" / "backup" / "2026-01-01T00-00-00-000Z"
    payload = bdir / "claude-skills" / "escaped"
    payload.mkdir(parents=True)
    (payload / "SKILL.md").write_text("crafted\n")
    (bdir / "backup.json").write_text(
        json.dumps(
            {
                "created": "2026-01-01T00:00:00.000Z",
                "entries": [
                    {
                        "original": str(home / ".claude" / "skills" / ".." / ".." / "escaped-restore"),
                        "backup": "claude-skills/escaped",
                    }
                ],
            },
            indent=2,
        )
        + "\n"
    )

    r_scoped = run(home, "uninstall", "--yes", "--hosts", "claude", "--restore")
    assert r_scoped.returncode == 0, r_scoped.stderr
    assert not (home / "escaped-restore").exists()

    r_full = run(home, "uninstall", "--yes", "--restore")
    assert r_full.returncode == 0, r_full.stderr
    assert not (home / "escaped-restore").exists()
    assert (payload / "SKILL.md").read_text() == "crafted\n"


def test_partial_install_failure_writes_backup_metadata_for_restore(home):
    foreign = make_foreign(home)
    (home / ".agents").mkdir(parents=True)
    (home / ".agents" / "skills").write_text("blocker\n")
    # Make manifest.json unwritable (a directory) to prove backup.finish() runs first and
    # a saveManifest failure never masks the original install error.
    (home / ".oh-my-writing" / "manifest.json").mkdir(parents=True)

    r = run(home, "install", "--yes", "--force")
    assert r.returncode == 1
    assert "oh-my-writing:" in r.stderr and "EISDIR" not in r.stderr.splitlines()[-1]
    assert "failed to save manifest" in r.stderr
    (backup_dir,) = list((home / ".oh-my-writing" / "backup").iterdir())
    assert (backup_dir / "backup.json").exists()

    (home / ".oh-my-writing" / "manifest.json").rmdir()
    (home / ".agents" / "skills").unlink()
    foreign.unlink()
    r_restore = run(home, "uninstall", "--yes", "--restore")
    assert r_restore.returncode == 0, r_restore.stderr
    assert not foreign.is_symlink() and (foreign / "SKILL.md").read_text() == "mine\n"


def test_crafted_manifest_trailing_slash_symlink_cannot_delete_external_target(home, tmp_path):
    assert run(home, "install", "--yes").returncode == 0
    manifest_path = home / ".oh-my-writing" / "manifest.json"
    outside = tmp_path / "outside-target"
    outside.mkdir()
    (outside / "precious.txt").write_text("precious\n")
    evil_link = home / ".claude" / "skills" / "evil-link"
    evil_link.symlink_to(outside)

    crafted = {
        "path": f"{evil_link}/",
        "kind": "copy",
        "skill": "evil-link",
        "host": "claude",
        "target": str(home / ".oh-my-writing" / "skills" / "evil-link"),
    }

    def inject():
        m = json.loads(manifest_path.read_text())
        m["entries"] = [e for e in m["entries"] if e.get("path") != crafted["path"]] + [crafted]
        manifest_path.write_text(json.dumps(m, indent=2) + "\n")

    inject()
    r_install = run(home, "install", "--yes")
    assert r_install.returncode == 0, r_install.stderr
    assert "ignored unsafe manifest entry" in r_install.stdout
    assert outside.is_dir() and (outside / "precious.txt").read_text() == "precious\n"
    assert evil_link.is_symlink()

    inject()
    r_uninstall = run(home, "uninstall", "--yes", "--hosts", "claude")
    assert r_uninstall.returncode == 0, r_uninstall.stderr
    assert "ignored unsafe manifest entry" in r_uninstall.stdout
    assert outside.is_dir() and (outside / "precious.txt").read_text() == "precious\n"
    assert evil_link.is_symlink()


def test_crafted_manifest_dot_segment_symlink_ignored_cleanly(home, tmp_path):
    assert run(home, "install", "--yes").returncode == 0
    manifest_path = home / ".oh-my-writing" / "manifest.json"
    outside = tmp_path / "outside-target"
    outside.mkdir()
    (outside / "precious.txt").write_text("precious\n")
    evil_link = home / ".claude" / "skills" / "evil-link"
    evil_link.symlink_to(outside)

    m = json.loads(manifest_path.read_text())
    m["entries"].append(
        {
            "path": f"{evil_link}/.",
            "kind": "copy",
            "skill": "evil-link",
            "host": "claude",
            "target": str(home / ".oh-my-writing" / "skills" / "evil-link"),
        }
    )
    manifest_path.write_text(json.dumps(m, indent=2) + "\n")

    r_install = run(home, "install", "--yes")
    assert r_install.returncode == 0, r_install.stderr
    assert "EINVAL" not in r_install.stderr
    assert "ignored unsafe manifest entry" in r_install.stdout
    assert outside.is_dir() and (outside / "precious.txt").read_text() == "precious\n"
    assert evil_link.is_symlink()
