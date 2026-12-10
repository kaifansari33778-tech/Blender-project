"""Install the Unlearn depthlight team (Historically-style Shorts) into a project folder.

    python install.py <project folder> [--force]

Copies:
  team/agents/            -> <project>/agents/            guides, checklists, research, code kits of 8 agents
  team/claude-agents/*.md -> <project>/.claude/agents/    the agent definitions (subagent types)
  team/project-docs/*.md  -> <project>/                   RULEBOOK.md, USER_STANDING_RULES.md, the 100-point studies
  team/assets/            -> <project>/assets/            host photo for the end card
  team/video-template/    -> <project>/video/_template/   renderer / timeline / captions / grade engine
  team/examples/<story>/  -> <project>/video/<story>/     two finished worked examples (crab_pulls, genius_habits)
Existing files are kept unless --force is given.
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEAM = HERE / "team"


def copy_tree(src, dst, force):
    n = 0
    for f in src.rglob("*"):
        if f.is_dir():
            continue
        out = dst / f.relative_to(src)
        if out.exists() and not force:
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, out)
        n += 1
    return n


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    if not args:
        print(__doc__)
        sys.exit(1)
    project = Path(args[0]).resolve()
    project.mkdir(parents=True, exist_ok=True)
    plan = [
        (TEAM / "agents", project / "agents"),
        (TEAM / "claude-agents", project / ".claude" / "agents"),
        (TEAM / "project-docs", project),
        (TEAM / "assets", project / "assets"),
        (TEAM / "video-template", project / "video" / "_template"),
    ]
    for story in sorted((TEAM / "examples").iterdir()):
        plan.append((story, project / "video" / story.name))
    for src, dst in plan:
        if src.exists():
            print(f"{src.name:16s} -> {dst}  ({copy_tree(src, dst, force)} files)")
    for d in ("reference/shorts", "agents/artist/out", "agents/artist/work"):
        (project / d).mkdir(parents=True, exist_ok=True)
    print("\nDone. Start a NEW session in that folder so the agent types are listed")
    print("(historically-writer/-director/-artist/-choreographer/-editor/-critic, memer, researcher).")


if __name__ == "__main__":
    main()
