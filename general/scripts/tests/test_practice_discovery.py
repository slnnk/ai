"""Offline checks for public practice discovery. All transport is replaced."""
import contextlib
import datetime
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location("discovery", Path(__file__).resolve().parents[1] / "practice_discovery.py")
D = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(D)
CAT = D.sources(datetime.date(2026, 12, 15))


def read(name, data, limit=8):
    return D.collect(name, CAT[name], limit, lambda _: data)


class HarnessCatalog(unittest.TestCase):
    def setUp(self):
        self.source = D.HARNESSES
        self.catalog = {self.source: CAT[self.source]}
        self.state = {"version": 1, "records": {}}
        self.projects = [dict(github_id=f"example/p{i}", category="tools",
                              description="Reusable CLI", tags=["Search"]) for i in range(10)]
        self.radar = [dict(github_id="Example/Early", desc="Preview")]

    def scan(self, limit=8, raw=None):
        if raw is None:
            raw = json.dumps(dict(meta=dict(project_count=len(self.projects)),
                                  projects=self.projects, radar=self.radar)).encode()
        with patch.object(D, "collect", return_value=read(self.source, raw, limit)):
            D.scan(self.state, self.catalog, limit)
        return self.state["last"]["counts"]

    def test_baseline_search_and_no_star_churn(self):
        self.projects[0]["archived"] = "2026-01-01"
        self.radar.append(dict(github_id="EXAMPLE/P2", desc="Duplicate"))
        self.assertEqual(self.scan(1)["new"], 10)
        self.assertEqual(len(self.state["harnesses"]["items"]), 10)
        self.projects.reverse()
        self.projects[0].update(stars=100, description="Revised")
        self.radar[0]["stars"] = 20
        self.assertEqual(self.scan()["new"], 0)
        self.assertEqual(len(self.state["records"]), 10)
        with tempfile.TemporaryDirectory() as tmp:
            D.save(Path(tmp) / "state.json", self.state)
            def search(*args):
                with contextlib.redirect_stdout(io.StringIO()) as out:
                    D.main(["--directory", tmp, "catalog", *args])
                return [json.loads(line) for line in out.getvalue().splitlines()]
            self.assertEqual(len(search("--query", "search")), 9)
            self.assertEqual(len(search("--query", "revised")), 1)
            hit, = search("--category", "radar", "--query", "EARLY")
            self.assertEqual(hit["url"], "https://github.com/example/early")

    def test_all_arrivals_and_promotion(self):
        self.scan()
        self.radar.extend(dict(github_id=f"org/new{i}", desc="Candidate") for i in range(4))
        self.assertEqual(self.scan(2)["new"], 4)
        row = self.state["records"]["https://github.com/org/new0"]
        row["review"] = "reviewed"
        old_id = row["id"]
        self.radar.reverse()
        self.assertEqual(self.scan(2)["new"], 0)
        self.assertEqual(row["review"], "reviewed")
        self.projects.append(dict(self.projects[0], github_id="Org/New0"))
        self.assertEqual(self.scan()["updated"], 1)
        self.assertEqual(row["review"], "pending")
        self.assertNotEqual(row["id"], old_id)
        self.assertEqual(self.scan()["updated"], 0)
        self.assertEqual(len(self.state["records"]), 15)

    def test_failed_or_incomplete_snapshot_preserves_inventory_and_queue(self):
        self.scan()
        self.projects.extend(dict(self.projects[0], github_id=f"new/p{i}") for i in range(2))
        self.scan(1)
        before = json.dumps(self.state["harnesses"])
        for raw in (b'{', b'{"projects":[],"radar":[],"meta":{"project_count":0}}',
                    b'{"projects":[{}],"radar":[],"meta":{"project_count":2}}',
                    b'{"projects":[{"github_id":"../bad"}],"radar":[],"meta":{"project_count":1}}'):
            self.scan(raw=raw)
            self.assertEqual(self.state["last"]["sources"][self.source]["status"], "failed")
            self.assertEqual(json.dumps(self.state["harnesses"]), before)
        self.assertEqual(len(self.state["records"]), 13)
        self.assertEqual(self.scan()["new"], 0)

    def test_import_legacy_catalog_with_buffer_is_idempotent(self):
        self.scan()
        self.state["records"].clear()
        self.state["harnesses"]["waiting"] = [dict(url="https://github.com/x/gone", name="Gone",
                                                    category="radar", description="Buffered")]
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            path = Path(tmp) / "state.json"
            D.save(path, self.state)
            args = ["--directory", tmp, "import-catalog"]
            D.main(args)
            first = path.read_bytes()
            D.main(args)
            self.assertEqual(path.read_bytes(), first)
            self.state = json.loads(first)
            self.assertEqual(len(self.state["records"]), 12)
            self.assertNotIn("waiting", self.state["harnesses"])
            self.assertEqual(self.scan()["new"], 0)

    def test_duplicate_from_another_source_keeps_review(self):
        self.scan()
        url = "https://github.com/org/known"
        D.merge(self.state["records"], {"new-repos": ([D.entry(url, "Known")], {})}, CAT, "before")
        row = self.state["records"][url]
        row["review"] = "skip"
        self.projects.append(dict(self.projects[0], github_id="ORG/known"))
        self.assertEqual(self.scan()["unchanged"], 1)
        self.assertEqual(row["review"], "skip")
        self.assertEqual(set(row["revisions"]), {"new-repos", self.source})

    def test_radar_reaches_queue_before_promotion_and_survives_removal(self):
        self.scan()
        self.radar.extend(dict(github_id=f"org/new{i}", desc="Candidate") for i in range(2))
        self.scan(1)
        self.radar.pop()
        self.scan(1)
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()) as out:
            D.save(Path(tmp) / "state.json", self.state)
            D.main(["--directory", tmp, "queue", "--source", self.source])
            rows = [json.loads(line) for line in out.getvalue().splitlines()]
            rows = [r for r in rows if r["project"].startswith("org/")]
            self.assertEqual([r["harness_category"] for r in rows], ["radar", "removed"])
            self.assertTrue(all(r["title"].startswith("[radar]") for r in rows))


class Sources(unittest.TestCase):
    def test_atom_and_rss_alias(self):
        atom = b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>T</title><link href="http://arxiv.org/abs/1234.1234v1"/><author><name>A</name></author></entry></feed>'
        row = read("arxiv", atom)[0][0]
        self.assertEqual(row["url"], "https://arxiv.org/abs/1234.1234")
        self.assertEqual(row["author"], "A")
        rss = b'<rss><channel><item><title>Title</title><link>https://example.org/a/?utm_source=b#c</link><description>Old</description></item></channel></rss>'
        old = read("google", rss)[0][0]
        self.assertEqual(old["url"], "https://example.org/a")
        self.assertNotEqual(old["revision"], read("google", rss.replace(b"Old", b"New"))[0][0]["revision"])

    def test_links_stay_on_site_and_deduplicate(self):
        page = b'<a href="/blog/post"><b>My latest post</b></a><a href="/blog/post/">Read</a><a href="https://invalid.org/blog/out">Outside</a>'
        rows, _ = read("openai", page)
        self.assertEqual([x["title"] for x in rows], ["My latest post"])
        self.assertEqual(read("openai", b"<html>not an index</html>")[1]["status"], "failed")

    def test_changelog_dates_are_distinct(self):
        data = b'<h2 id="date-2026-01-03">Date</h2><h3>New</h3><h2 id="date-2026-01-01">Date</h2><h3>Old</h3></article>'
        rows, _ = read("deepseek", data)
        self.assertEqual(len(set(x["url"] for x in rows)), 2)
        self.assertEqual(rows[1]["title"], "2026-01-01 Old")

    def test_empty_and_failure_are_distinct(self):
        self.assertEqual(read("arxiv", b"<feed/>")[1]["status"], "empty")
        self.assertEqual(read("new-repos", b'{"items":[]}')[1]["status"], "empty")
        for source, data in [("new-repos", b'{"items":[],"incomplete_results":true}'),
                             ("google", b"<html/>"), ("google", b"<rss/>"),
                             ("skills-vercel", b"bad"), ("arxiv", b"<feed><entry/></feed>"),
                             ("anthropic", b"blocked"), ("huggingface", b'[null]')]:
            self.assertEqual(read(source, data)[1]["status"], "failed")

    def test_fallback_keeps_owner_and_partial_failure(self):
        calls = []
        def transport(url):
            calls.append(url)
            if len(calls) == 2:
                raise TimeoutError("private diagnostic detail")
            return b'{"skills":[{"id":"a/b/c","name":"c","source":"a/b"}]}'
        spec = ("skill", "skills", D.SKILLS + "q=two+words&owner=a")
        rows, info = D.collect("test", spec, 8, transport)
        self.assertEqual((len(rows), info["status"], len(calls)), (1, "partial", 3))
        self.assertTrue(all("owner=a" in url for url in calls))
        self.assertNotIn("private", str(info))

    def test_alias_across_catalog_and_manifest(self):
        file = b"---\nname: agent-browser\n---\nexample"
        a = "manifest-agent-browser"
        b = "skills-vercel"
        data = b'{"skills":[{"id":"vercel-labs/agent-browser/agent-browser","source":"vercel-labs/agent-browser","name":"agent-browser","installs":1}]}'
        records = {}
        def update(manifest, stamp):
            return D.merge(records, {a: read(a, manifest), b: read(b, data)}, CAT, stamp)
        self.assertEqual(update(file, "one")["duplicates"], 1)
        row = next(iter(records.values()))
        row["review"] = "reviewed"
        original = row["id"]
        self.assertEqual(update(file, "two")["unchanged"], 1)
        self.assertEqual(row["review"], "reviewed")
        self.assertEqual(update(file + b" changed", "three")["updated"], 1)
        self.assertNotEqual(original, row["id"])
        self.assertEqual(row["review"], "pending")
        self.assertEqual(len(row["revisions"]), 2)

    def test_bad_scheme_and_tracking(self):
        for url in ("file:///x", "javascript:alert(1)", "https://somebody@example.com/x"):
            with self.assertRaises(ValueError):
                D.canonical(url)
        self.assertEqual(D.canonical("https://GitHub.com/Some/Repo.git/"), "https://github.com/some/repo")
        self.assertNotEqual(D.canonical("https://example.org/?id=1"), D.canonical("https://example.org/?id=2"))

    def test_persistent_history_on_failure_and_stale_acknowledgement(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = ["--directory", tmp]
            path = Path(tmp) / "state.json"
            def scan(data):
                with patch.object(D, "collect", return_value=read("google", data)):
                    return D.main(args + ["scan", "--source", "google"])
            def record():
                return next(iter(json.loads(path.read_text())["records"].values()))
            data = b'<rss><channel><item><title>Initial</title><link>https://example.org/x</link></item></channel></rss>'
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(scan(data), 0)
                first = record()["id"]
                D.main(args + ["mark", "skip", first])
                self.assertEqual(scan(b"<broken>"), 1)
                self.assertEqual(record()["review"], "skip")
                self.assertEqual(scan(data), 0)
                self.assertEqual(record()["review"], "skip")
                self.assertEqual(scan(data.replace(b"Initial", b"Revised")), 0)
                with self.assertRaises(ValueError):
                    D.main(args + ["mark", "reviewed", record()["id"], first])
                self.assertEqual(record()["review"], "pending")
                with contextlib.redirect_stdout(io.StringIO()) as output:
                    D.main(args + ["queue", "--changed"])
                    self.assertEqual(json.loads(output.getvalue())["title"], "Revised")

    def test_http_failure_preserves_status(self):
        def fail(url):
            raise D.HTTPError(url, 503, "failed", {}, None)
        rows, info = D.collect("openai", CAT["openai"], 2, fail)
        self.assertEqual((rows, info["errors"]), ([], ["HTTP 503"]))

    def test_story_has_inspectable_source_but_makes_no_extra_request(self):
        hits = [dict(title="Example", objectID="123", url="https://example.org/a?utm_source=hn")]
        rows, info = read("hacker-news", json.dumps(dict(hits=hits)).encode())
        self.assertEqual(info["requests"], 1)
        self.assertEqual(rows[0]["article"], "https://example.org/a")
        self.assertEqual(rows[0]["url"], "https://news.ycombinator.com/item?id=123")

    def test_only_declared_network_targets(self):
        self.assertTrue(all(spec[2].startswith("https://") for spec in CAT.values()))
        with self.assertRaises(ValueError):
            D.SameHost().redirect_request(D.Request("https://example.org/"), None,
                                          302, "", {}, "https://another.invalid/")
        for invalid in ("../x/y", "a/../x", "a/b/c?d"):
            raw = json.dumps(dict(skills=[dict(id=invalid, source="a/b", name="c")])).encode()
            self.assertEqual(read("skills-vercel", raw)[1]["status"], "failed")

    def test_damaged_state_is_not_reset(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.json"
            path.write_text("{bad")
            with self.assertRaises(ValueError):
                D.main(["--directory", tmp, "scan"])
            self.assertEqual(path.read_text(), "{bad")

    def test_project_revision_and_bounded_search(self):
        sha = "a" * 40
        name = "vercel-labs/skills"
        data = json.dumps([dict(sha=sha)]).encode()
        record = read(name, data)[0][0]
        self.assertNotEqual(record["revision"], read(name, data.replace(sha.encode(), b"b"*40))[0][0]["revision"])
        self.assertEqual(read("vercel-labs", b'[{"full_name":"vercel-labs/skills"}]')[0], [])
        hits = [dict(title="Example", objectID=str(i)) for i in range(10)]
        self.assertEqual(len(read("hacker-news", json.dumps(dict(hits=hits)).encode(), 3)[0]), 3)
