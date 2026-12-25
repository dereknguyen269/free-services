import sys
from datetime import date
from pathlib import Path
import unittest
import yaml
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from review_pr import review, safe_url, md, load_yaml

TODAY=date(2026,12,25)
S={"name":"Example","url":"https://example.com/","free":"🟢⚡","limits":"100 calls/day","card":False,"verified":"2026-12-24"}
def catalog(rows):
    return yaml.safe_dump({"categories":[{"id":"hosting","name":"Hosting","services":rows}]}, allow_unicode=True)
def readme(row=S):
    return "# ☁️ Hosting\n| Service | Free | Limits | Card | Verified |\n| [Example](https://example.com/) | 🟢⚡ | 100 calls/day | ❌ | 2026-12-24 |\n"
BODY="""Service: Example
Category: Hosting
URL: https://example.com/
Pricing / terms URL: https://example.com/pricing https://example.com/terms
Free-tier limits: 100 calls/day
Card required (yes/no/varies): no
Type (free forever / credits / trial): free forever
Commercial use allowed (yes/no/unknown + link to terms): yes
Sleep, pause, expiry, or data-retention behavior: no expiry
Last verified date (YYYY-MM-DD): 2026-12-24
Notes / where you hit the wall: 100/day
README and YAML sections changed: Hosting
"""
def run(rows=None,before=None,body=BODY,after_md=None,files=("README.md","data/services.yaml")):
    return review(catalog(before or []), catalog(rows if rows is not None else [S]), "", readme() if after_md is None else after_md,body,TODAY,files)
def codes(r):
    return {f["code"] for f in r["findings"]}
class ReviewTests(unittest.TestCase):
    def test_clean_is_never_factual_approval(self):
        r=run()
        self.assertFalse(any(f["level"]=="BLOCK" for f in r["findings"]))
        self.assertIn("fact-check-required",codes(r))
        self.assertIn("Not a factual approval",md(r))
    def test_no_change_legacy_incomplete(self):
        legacy={"name":"Old","url":"https://old.example/"}
        self.assertEqual(run([legacy],[legacy],files=())["findings"],[])
    def test_future_dates(self):
        self.assertIn("invalid-date",codes(run([{**S,"verified":"2026-12-26"}])))
    def test_missing_card(self):
        row={k:v for k,v in S.items() if k!="card"}
        self.assertIn("missing-card",codes(run([row])))
    def test_card_conflict(self):
        self.assertIn("claimed-card",codes(run([{**S,"card":True}])))
    def test_duplicate_in_group(self):
        self.assertIn("invalid-catalog",codes(run([S,S])))
    def test_bad_url(self):
        self.assertIn("invalid-url",codes(run([{**S,"url":42}])))
        self.assertIn("invalid-url",codes(run([{**S,"url":"https://127.0.0.1/"}])))
    def test_unsafe_sources(self):
        self.assertIn("missing-official-source",codes(run(body=BODY.replace("https://example.com/pricing https://example.com/terms","https://127.0.0.1/"))))
    def test_missing_readme(self):
        self.assertIn("missing-readme",codes(run(after_md="# Other\n* [Example](https://example.com/)")))
    def test_readme_link_wrong(self):
        self.assertIn("readme-url-mismatch",codes(run(after_md=readme().replace("example.com/","other.example/"))))
    def test_readme_date_wrong(self):
        self.assertIn("readme-date-mismatch",codes(run(after_md=readme().replace("2026-12-24","2026-12-23"))))
    def test_removed_service_stale_readme(self):
        self.assertIn("stale-readme",codes(run([],before=[S])))
    def test_affiliation_not_reject(self):
        r=run(body=BODY+"\nDisclosure: I run Example.")
        self.assertIn("affiliation",codes(r))
        self.assertFalse(any(f["level"]=="BLOCK" for f in r["findings"]))
    def test_duplicate_yaml_key_and_alias(self):
        for raw in ("categories: []\ncategories: []","categories: &a []\nother: *a"):
            with self.assertRaises(ValueError):
                load_yaml(raw)
    def test_url_checks_no_network(self):
        for u in (None,12,"http://example.com","https://user@example.com","https://example.com:8443","https://foo.local","https://[::1]","https://2130706433","https://example.com\n"):
            self.assertFalse(safe_url(u),u)
        self.assertTrue(safe_url("https://docs.example.com/pricing"))
    def test_missing_source_not_approve(self):
        r=run(body="")
        self.assertIn("missing-official-source",codes(r))
        self.assertIn("fact-check-required",codes(r))
    def test_markdown_escaping(self):
        raw={"findings":[{"level":"REVIEW","service":"<img src=x>","message":"[click](https://bad.example) | hi"}],"changes":[]}
        s=md(raw)
        self.assertNotIn("<img",s)
        self.assertNotIn("[click]",s)
    def test_non_catalog_files(self):
        self.assertIn("other-files",codes(run(files=("README.md","data/services.yaml",".github/workflows/x.yml"))))
    def test_subgroup(self):
        row={**S}
        old={"categories":[{"id":"tools","name":"Developer Tools","subgroups":[{"name":"CI/CD","services":[]}]}]}
        new={"categories":[{"id":"tools","name":"Developer Tools","subgroups":[{"name":"CI/CD","services":[row]}]}]}
        r=review(yaml.safe_dump(old),yaml.safe_dump(new),"","# 🧑‍💻 Developer Tools\n## CI/CD\n* [Example](https://example.com/): 100 calls/day",BODY.replace("Category: Hosting","Category: Developer Tools"),TODAY)
        self.assertNotIn("missing-readme",codes(r))
if __name__=="__main__":
    unittest.main()
