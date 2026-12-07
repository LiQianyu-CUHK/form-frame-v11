"""Build the explicitly limited GitHub Pages edition from the preserved v11.

Run with the existing local project Python; the published site needs no Python.
No training, generation, new combinations or new model selection occurs.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    serialized = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    # Provenance may identify the project, but must not publish a local home path.
    serialized = serialized.replace("/Users/apple/Desktop/Groupwork", "Groupwork")
    path.write_text(serialized + "\n")


def replace_function(text, name, replacement):
    pattern = r"^(?:async )?function " + re.escape(name) + r"\([^\n]*\n"
    text, count = re.subn(pattern, lambda _: replacement.strip() + "\n", text, count=1, flags=re.M)
    if count != 1:
        raise ValueError("Cannot replace " + name)
    return text


def portable(text):
    # Every HTML page lives at the same directory level. Never assume domain root.
    text = re.sub(r"([\"'])/research(?=[?\"'])", r"\1./research.html", text)
    text = re.sub(r"([\"'])/model-case(?=[?\"'])", r"\1./model-case.html", text)
    text = re.sub(r"([\"'])/(style\.css|favicon\.svg|[\w-]+\.js)", r"\1./\2", text)
    text = re.sub(r"([\"'])/\1", r"\1./\1", text)
    return text


def build(source):
    before = {str(p.relative_to(source)): digest(p) for p in sorted(source.rglob("*"))
              if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store"}
    sys.path.insert(0, str(source))
    from recommendations import Options
    from engine import read
    data = source / "demo_001/data"
    bootstrap = {name: read(data / filename) for name, filename in {
        "results": "results.json", "archives": "archives.json", "creative": "creative.json",
        "cases": "cases.json", "sensitivity": "sensitivity_example.json", "qa": "qa_contract.json",
    }.items()}
    options = Options(bootstrap)
    bootstrap.update(brief_contract=options.contract(), worked_case=read(data / "worked_case.json"),
                     replay=read(source / "demo_001/validation_replay.json"),
                     writer={"ready": False, "local_only": False, "mode": "archived-static-examples"},
                     publication={"mode": "static", "new_generation": False, "live_inference": False})
    save(ROOT / "data/bootstrap.json", bootstrap)
    save(ROOT / "data/worked-options.json", options.recommend(options.worked_brief()))
    index = read(data / "graph_index.json")
    assert len(index) == 230
    save(ROOT / "data/graph_index.json", index)
    for relative in index.values():
        target = ROOT / "data" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(data / relative, target)
    for key, filename in {"breakfast": "generated_live_breakfast.json", "older": "generated_older.json", "repair": "generated_repair.json"}.items():
        plan = read(source / "qa" / filename)
        assert len(plan["options"]) == 2 and all(len(o["storyboard"]) == 5 for o in plan["options"])
        translations = {}
        if key == "breakfast":
            for language, name in [("en", "translated_english.json"), ("zh-Hant", "translated_traditional.json")]:
                translated = read(source / "qa" / name)
                assert translated["plan_id"] == plan["plan_id"]
                translations[language] = translated
        plan["translations"] = translations
        plan["publication"] = {"kind": "saved-fictional-example", "live_generated": False,
                               "source": "website_v11/qa/" + filename}
        save(ROOT / "data/examples" / (key + ".json"), plan)
    for path in (source / "static").iterdir():
        if path.is_file() and path.suffix in (".js", ".css", ".html", ".svg"):
            target = ROOT / ("app.js" if path.name == "studio.js" else path.name)
            if path.name == "app.js":
                continue
            content = path.read_text()
            if path.suffix in (".html", ".js"):
                content = portable(content)
            if path.suffix == ".html":
                content = content.replace('<script src="./art.js"', '<script src="./site-mode.js" defer></script><script src="./art.js"')
                content = content.replace('</head>', '<link rel="stylesheet" href="./pages.css"></head>')
                content = content.replace('Brief-specific Creative Studio', 'Research & Saved Creative Examples')
                content = content.replace('Develop a specific advertising brief into distinct creative ideas, actual copy and shot plans, with inspectable research.', 'Explore saved creative examples, source evidence, 230 advertising graphs and archived GNN results. Static research demonstration.')
            target.write_text(content)
    locale = (ROOT / "locale.js").read_text()
    locale = replace_function(locale, "api", "async function api(path,body){return window.PagesAPI(path,body);}")
    locale = locale.replace('${langs()}</header>', '${langs()}</header>${window.PagesBanner()}')
    (ROOT / "locale.js").write_text(locale)
    studio = (ROOT / "app.js").read_text()
    studio = studio.replace("view==='brief'){$('raw-form')", "view==='brief'&&$('raw-form')){$('raw-form')")
    studio = studio.replace("view==='review'){$('review-form')", "view==='review'&&$('review-form')){$('review-form')")
    studio = replace_function(studio, "briefPage", '''function briefPage(){return `<main id="main" class="container workspace"><button class="btn quiet" data-action="home">${t('back')}</button><div class="pagehead"><p class="eyebrow">${t('savedExamples')}</p><h1 tabindex="-1">${t('chooseExample')}</h1><p>${t('exampleBoundary')}</p></div><div class="how-grid">${[['breakfast','sampleBreakfast','sampleBreakfastText'],['older','sampleOlder','sampleOlderText'],['repair','sampleRepair','sampleRepairText']].map(([key,label,description])=>`<article class="how-card"><h2>${t(label)}</h2><p>${t(description)}</p><button class="btn primary section-gap" data-action="sample" data-sample="${key}">${t('openExample')}</button></article>`).join('')}</div><a class="btn secondary section-gap" href="./research.html">${t('navResearch')}</a></main>`;}''')
    studio = replace_function(studio, "loadSample", '''async function loadSample(key){try{error='';plan=await FF.savedExample(key);brief=structuredClone(plan.brief);raw=brief.raw_text;duration=brief.duration;active='A';tab='board';translations=structuredClone(plan.translations||{});view='options';render(true);}catch(e){error=e.message;toast('error');}}''')
    studio = replace_function(studio, "translateIfNeeded", "async function translateIfNeeded(){return;}")
    studio = replace_function(studio, "steps", '''function steps(){return `<div class="progress" aria-label="${t('savedExamples')}">${[['brief','savedExamples'],['options','compare'],['story','story']].map(([v,k])=>`<span ${view===v?'aria-current="step"':''}>${t(k)}</span>`).join('')}</div>`;}''')
    studio = replace_function(studio, "draftNotice", '''function draftNotice(){return `<p class="draft-language">${t('savedDraft')} · ${t('generatedLanguage')}: ${langName(draftLanguage())}${FF.lang!==draftLanguage()?' · '+t('translationBoundary'):''}</p>`;}''')
    studio = studio.replace("case'edit':brief={...structuredClone(plan.brief),questions:[]};raw=brief.raw_text;duration=brief.duration;view='review';error='';render(true);break;", "case'edit':view='brief';error='';render(true);break;")
    studio = studio.replace('href="./model-case.html" class="btn quiet"', 'href="./model-case.html" class="btn quiet"')
    (ROOT / "app.js").write_text(studio)
    model = (ROOT / "model-case.js").read_text().replace("${t('modelIntro')}</p>", "${t('modelIntro')}</p><p class=\"note-box\">${t('archivedComparison')}</p>")
    model = model.replace("Return to the personalised creative studio", "Return to saved creative examples").replace("返回个性化创意工作台", "返回创意示例").replace("返回個人化創意工作台", "返回創意示例")
    (ROOT / "model-case.js").write_text(model)
    (ROOT / ".nojekyll").touch()
    save(ROOT / "source_manifest.sha256.json", {"source": "website_v11", "files": before})
    after = {str(p.relative_to(source)): digest(p) for p in sorted(source.rglob("*"))
             if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store"}
    assert before == after, "The source version must remain unchanged"
    print(json.dumps({"graphs": len(index), "pairs": len(bootstrap["creative"]["candidates"]),
                      "examples": 3, "source_files_unchanged": len(before)}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    build(parser.parse_args().source.resolve())
