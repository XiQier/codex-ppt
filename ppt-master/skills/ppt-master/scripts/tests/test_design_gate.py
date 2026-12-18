"""Default gate integration tests using synthetic renderer records."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import design_gate as gate


class Gates(unittest.TestCase):
    def put(self, path, data):
        target = self.p / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(data, Image.Image):
            data.save(target)
        else:
            target.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")
        return dict(path=path, sha256=gate.digest(target))

    def pair(self, stem, color=10, picture=False):
        svg = '<svg viewBox="0 0 640 360"><rect width="300" height="100" fill="rgb(%s,0,0)"/>' % color
        if picture:
            svg += '<image href="../images/hero.png"/>'
        source = self.put(stem+'.svg', svg+'</svg>')
        image = Image.new("RGB", (640, 360))
        image.paste((color, 0, 0), (0, 0, 300, 100))
        render = self.put(stem+'.png', image)
        base = self.p / 'analysis/prototypes' if 'prototypes/' in stem else self.p
        self.put(stem+'.render.json', dict(gate.render_inputs(base, self.p/source["path"]),
                 png=render["sha256"], renderer="test", version="1", rendered_at=1))
        return dict(source=source, render=render, observation="Subject stays clear of title", status="pass")

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.p = Path(tmp.name).resolve()
        candidates = [dict(self.pair('analysis/design/04/r01/'+k, n), id=k)
                      for k, n in zip("ABC", (100, 150, 200))]
        choice = dict(candidates[1], decision="Approved B")
        evidence = self.put("chat.json", dict(selected_direction="B", status="confirmed"))
        choice["confirmation_sha256"] = evidence["sha256"]
        approval = self.put("approval.json", dict(selected_direction="B", user_evidence="I choose B",
            confirmation_sha256=evidence["sha256"], svg_sha256=choice["source"]["sha256"],
            png_sha256=choice["render"]["sha256"]))
        review = self.put("review.md", "Reviewed caption and lighting")
        self.r = dict(profile="default", reviewer=dict(mode="human", access="Assigned editor"),
            confirmation=dict(surface="chat", stage1="brief", stage2="B", user_evidence="I choose B",
                              approval=approval, evidence=evidence),
            g1=dict(status="pass", direction=choice, review=review, candidates=candidates),
            reference_fidelity=dict(required=False))
        spec = self.put("design_spec.md", "### Slide 01")
        lock = self.put("spec_lock.md", "locked")
        self.put("analysis/editorial.json", {})
        deps = [self.put(f"analysis/design/{i:02d}/handoff.md", f"Decision {i}") for i in range(1, 7)]
        img = Image.new("RGB", (200, 200), "blue")
        asset = self.put("images/hero.png", img)
        self.put("analysis/prototypes/images/hero.png", img)
        self.page = "analysis/design/pages/P01/"
        for name in ("05-brief.md", "06-design.md"):
            text = (SCRIPTS.parent/"design/templates/pages"/name).read_text(encoding="utf-8")
            text = text.replace("{page}", "P01").replace("Status: pending", "Status: ready")
            text = text.replace("Direction: pending", "Direction: "+choice["source"]["sha256"])
            if name.startswith("06"):
                text = text.replace("Brief: pending", "Brief: "+brief["sha256"])
                text = text.replace("Assets: []", 'Assets: ["images/hero.png"]')
            for h in text.splitlines():
                if h.startswith("## "):
                    body = {"## Content": "|Revenue|Headline|Annual report|No link|",
                            "## Typography and color": "|Heading|Arial|24px 700|#ffffff / #001122|Contrast|"}
                    text = text.replace(h+'\n', h+'\n'+body.get(h, "Project details")+'\n')
            brief = self.put(self.page+name, text)
        checks = dict(content="Exact title", typography_color="Contrast verified",
                      composition="Subject on left", asset_fit="No clipped edges")
        self.release = dict(dependencies=deps[1:4], checks=checks, risks=["hero"], assets=[
            dict(asset, usage="required", purpose="hero", provenance="client", rights="approved",
                 inspection="clear edges", status="pass", detail="sharp", color="blue",
                 crop="complete", authenticity="supplied", crop_px=[0,0,200,200], display_px=[150,150])])
        self.put(self.page+"release.json", self.release)
        version, _ = gate.page_inputs(self.p, self.r, self.p/choice["source"]["path"])
        self.r["g2"] = dict(status="pass", review=review, design_sha256=version,
            pages=[dict(self.pair("analysis/prototypes/svg_output/01", picture=True),
                        slide_id="P01", risks=["hero"])])
        self.r["svg"] = dict(status="pass", review=review, design_sha256=version,
            inputs=[spec, lock, asset], pages=[dict(self.pair("svg_output/01", picture=True),
                                                  slide_id="P01", checks=checks)])

    def run_gate(self, phase="export"):
        self.put("validation/design-gates.json", self.r)
        gate.check(self.p, phase, svg_files=[self.p/"svg_output/01.svg"])

    def test_visual_review_contract(self):
        self.put("validation/visual-review.version", "1")
        for stage, phase in (("g1", "plan"), ("g2", "production"), ("svg", "export")):
            with self.assertRaisesRegex(ValueError, stage + r"\.visual_review"):
                self.run_gate(phase)
            self.r[stage]["visual_review"] = {
                field: "P01: chart labels lead the eye" for field in gate.VISUAL_FIELDS[stage]
            }
            self.run_gate(phase)
        self.r["pptx"] = dict(visual_review=dict(audience_result="The trend is visible", fidelity="TBD"))
        with self.assertRaisesRegex(ValueError, "pptx.visual_review.fidelity"):
            gate.check_visual_reviews(self.p, self.r, "delivery")
        self.r["pptx"]["visual_review"]["fidelity"] = "Labels match SVG"
        gate.check_visual_reviews(self.p, self.r, "delivery")

    def test_outline_to_composition(self):
        self.put("validation/visual-review.version", "2")
        review = {field: "Revenue trend" for field in gate.VISUAL_FIELDS["g1"]}
        self.r["g1"]["visual_review"] = review
        for key in ("outline", "reference_learning", "deck_tone"):
            with self.assertRaisesRegex(ValueError, key):
                self.run_gate("plan")
            review[key] = "P01: compare actual and target"
        self.run_gate("plan")
        basis = self.release["composition_basis"] = {}
        for field in ("content", "observation", "decision"):
            self.put(self.page+"release.json", self.release)
            with self.assertRaisesRegex(ValueError, "composition_basis." + field):
                self.run_gate("prepare")
            basis[field] = "Keep both years visible"
        self.put(self.page+"release.json", self.release)
        self.run_gate("prepare")

    def test_split_plan_and_joint_composition(self):
        self.put("validation/visual-review.version", "3")
        g1 = self.r["g1"]
        g1["visual_review"] = {k: "Compare targets" for k in gate.VISUAL_FIELDS["g1"]
                               + ("outline", "reference_learning", "deck_tone")}
        outline = "### Part 1: Results\n#### Slide 01 - Revenue\nQuestion and evidence"
        g1["outline_file"] = self.put(str(gate.OUTLINE), outline)
        self.run_gate("plan")
        with self.assertRaisesRegex(ValueError, "Move slide"):
            self.run_gate("prepare")
        spec = self.put("design_spec.md", "## I. Brief\n## X. Speaker Notes Requirements")
        self.release["composition_basis"] = dict(content="Revenue", observation="Left area", decision="Align left")
        self.put(self.page+"release.json", self.release)
        brief, design = [self.p/self.page/name for name in ("05-brief.md", "06-design.md")]
        before = gate.digest(brief)
        def fields(value):
            return "\n<!-- page-fields -->\n" + value + "\n<!-- /page-fields -->\n"
        brief.write_text(brief.read_text(encoding="utf-8")+fields("- **Title**: Revenue"), encoding="utf-8")
        body = design.read_text(encoding="utf-8").replace(before, gate.digest(brief))
        body += fields("- **Composition**: Hero")
        for role in gate.ROLES + ("commercial-photographer",):
            design.write_text(body, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, role):
                self.run_gate("prepare")
            body += role + ": Keep left labels visible\n"
        design.write_text(body, encoding="utf-8")
        self.run_gate("prepare")
        view = gate.read_plan(self.p/"design_spec.md")
        self.assertIn("#### Slide 01 - Revenue", view)
        self.assertIn("**Composition**: Hero", view)
        self.assertEqual(spec["sha256"], gate.digest(self.p/"design_spec.md"))
        self.put(str(gate.OUTLINE), outline+" revised")
        with self.assertRaisesRegex(ValueError, "Stale evidence"):
            self.run_gate("plan")

    def test_visual_review_opt_in(self):
        self.r["visual_review_version"] = 1
        with self.assertRaisesRegex(ValueError, "benchmark"):
            self.run_gate("prepare")
        self.r["visual_review_version"] = True
        with self.assertRaisesRegex(ValueError, "Unsupported"):
            self.run_gate("plan")

    def test_default(self):
        for phase in ("plan", "prepare", "production", "export"):
            self.run_gate(phase)

    def test_ui_adjusted(self):
        self.put("confirm_ui/template_selection.json", dict(selection_sha256="selection"))
        self.r["confirmation"].update(surface="ui", evidence=self.put("confirm_ui/result.json",
            dict(stage="final", status="confirmed", selected_direction="B", direction_adjusted=True,
                 selection_sha256="selection")))
        with self.assertRaisesRegex(ValueError, "fresh chat"):
            self.run_gate("plan")

    def test_outside_candidates(self):
        self.r["g1"]["candidates"][1] = dict(self.pair("analysis/design/04/r01/D", 60), id="D")
        with self.assertRaisesRegex(ValueError, "outside"):
            self.run_gate("plan")

    def test_no_reviewer(self):
        del self.r["reviewer"]
        with self.assertRaisesRegex(ValueError, "independent reviewer"):
            self.run_gate("plan")

    def test_quick(self):
        self.put("validation/design-gates.json", dict(profile="quick",
            g1=dict(status="pass", review=self.r["g1"]["review"]), g2=self.r["g2"], svg=self.r["svg"]))
        gate.check(self.p, "export", quick=True, svg_files=[self.p/"svg_output/01.svg"])

    def test_page_init_resume(self):
        import subprocess
        self.put("analysis/design/index.md", "Existing project")
        before = gate.digest(self.p/self.page/"06-design.md")
        subprocess.run([sys.executable, "-B", str(SCRIPTS.parent/"design/scripts/init_pages.py"),
                        str(self.p), "2"], check=True, capture_output=True)
        self.assertEqual(before, gate.digest(self.p/self.page/"06-design.md"))
        self.assertTrue((self.p/"analysis/design/pages/P02/release.json").is_file())
        self.run_gate()

    def test_selection(self):
        self.r["confirmation"]["stage2"] = "A"
        with self.assertRaisesRegex(ValueError, "selected ID"):
            self.run_gate("plan")

    def test_render_sidecar(self):
        from unittest.mock import MagicMock, patch
        import visual_review
        row = self.r["svg"]["pages"][0]
        browser_api = MagicMock()
        playwright = browser_api.sync_playwright.return_value.__enter__.return_value
        browser = playwright.chromium.launch.return_value
        browser.version = "test-browser"
        pg = browser.new_context.return_value.new_page.return_value
        pg.screenshot.return_value = (self.p/row["render"]["path"]).read_bytes()
        svg = (self.p/row["source"]["path"]).read_text(encoding="utf-8")
        with patch.dict(sys.modules, {"playwright.sync_api": browser_api}), patch.object(
                visual_review, "fetch_slide_content", return_value=svg):
            result = visual_review.render_pages("http://localhost", ["01.svg"],
                                                self.p/".preview", design_proof=True)
        self.assertTrue(result[0]["ok"], result)
        row["render"]["path"] = ".preview/01.png"
        self.run_gate()
        self.put("images/hero.png", Image.new("RGB", (200, 200), "green"))
        with self.assertRaisesRegex(ValueError, "stale render"):
            gate.verify_render(self.p, row)

    def test_render_replaced(self):
        self.r["svg"]["pages"][0]["render"] = self.r["g1"]["direction"]["render"]
        with self.assertRaisesRegex(ValueError, "stale render"):
            self.run_gate()

    def test_missing_hero(self):
        self.r["svg"]["pages"][0].update(self.pair("svg_output/01"))
        with self.assertRaisesRegex(ValueError, "missing required"):
            self.run_gate()

    def test_placeholder_and_bad_type(self):
        f = self.p/self.page/"06-design.md"
        text = f.read_text(encoding="utf-8")
        for before, after in [("Arial", "x"), ("24px", "small"), ("#ffffff", "white")]:
            self.put(self.page+f.name, text.replace(before, after))
            with self.assertRaisesRegex(ValueError, "incomplete table|invalid size"):
                self.run_gate("prepare")

    def test_research_changed(self):
        self.put("analysis/design/03/handoff.md", "Revised findings")
        with self.assertRaisesRegex(ValueError, "Stale evidence"):
            self.run_gate("prepare")

    def test_risk(self):
        self.r["g2"]["pages"][0]["risks"] = ["other"]
        with self.assertRaisesRegex(ValueError, "planned risks"):
            self.run_gate("production")

    def test_insufficient_resolution(self):
        self.release["assets"][0]["display_px"] = [500, 500]
        self.put(self.page+"release.json", self.release)
        with self.assertRaisesRegex(ValueError, "crop detail"):
            self.run_gate("prepare")

    def test_optional_and_source(self):
        gate.validate_usage("P01", set(), dict(allowed={"optional"}, required=set()))
        with self.assertRaisesRegex(ValueError, "unexpected"):
            gate.validate_usage("P01", {"source"}, dict(allowed={"optional"}, required=set()))


if __name__ == "__main__":
    unittest.main()
