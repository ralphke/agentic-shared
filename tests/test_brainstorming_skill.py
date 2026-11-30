from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".github/skills/brainstorming/SKILL.md"


def test_brainstorming_skill_is_opt_in_and_read_only():
    content = " ".join(SKILL.read_text(encoding="utf-8").split())

    assert content.startswith("--- name: brainstorming")
    assert "Do not auto-start this skill for every idea" in content
    assert "one thoughtful, open-ended question at a time" in content
    assert "only when the user is stuck or explicitly asks for clarification" in content
    assert "Brainstorming alone is read-only" in content
    assert "MUST NOT initialize OpenSpec" in content
    assert "A decline, silence, pause, or unanswered question is not Proceed" in content


def test_idea_intake_exposes_optional_brainstorming_without_bypassing_capture():
    idea_skill = (ROOT / ".github/skills/idea-to-spec/SKILL.md").read_text(
        encoding="utf-8"
    )
    kickoff = " ".join((
        ROOT / ".github/skills/software-fabric-kickoff/SKILL.md"
    ).read_text(encoding="utf-8").split())
    template = (ROOT / "openspec/templates/idea-to-spec.md").read_text(
        encoding="utf-8"
    )
    issue_template = (
        ROOT / ".github/ISSUE_TEMPLATE/idea-capture.yml"
    ).read_text(encoding="utf-8")
    orchestrator = (
        ROOT / ".github/workflows/sdlc-orchestrator.yml"
    ).read_text(encoding="utf-8")

    for content in (idea_skill, kickoff, template):
        assert "brainstorming" in content
        assert "Proceed" in content
    assert "opt-in" in idea_skill
    assert "A decline or an unanswered offer does not authorize capture" in kickoff
    assert "/brainstorming" in issue_template
    assert "/brainstorming" in orchestrator


def test_idea_capture_spec_requires_optional_socratic_flow():
    spec = (ROOT / "openspec/specs/idea-capture/spec.md").read_text(
        encoding="utf-8"
    )

    assert "### Requirement: Optional Socratic Brainstorming" in spec
    assert "#### Scenario: Requester opts into brainstorming" in spec
    assert "#### Scenario: Requester declines brainstorming" in spec
    assert "#### Scenario: Brainstorming is paused" in spec
    assert "silence or partial brainstorming is not treated as Proceed" in spec
