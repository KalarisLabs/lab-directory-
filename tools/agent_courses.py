"""Course Architect agent: builds the 5 course tracks (pages + data/courses.json)."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import esc, page, write_json
from data_courses import COURSES

def build():
    cards = []
    tracks_out = []
    for slug, title, tagline, modules in COURSES:
        total_lessons = sum(len(ls) for _, ls in modules)
        free = sum(1 for _, ls in modules for _, _, f in ls if f)
        cards.append(f'<a class="card" href="/courses/{slug}/"><b>{esc(title)}</b>'
                     f'<span>{len(modules)} modules · {total_lessons} lessons · {free} free</span></a>')
        mod_html = []
        for mtitle, lessons in modules:
            free_m = sum(1 for _, _, f in lessons if f)
            rows = "".join(
                f"<tr><td>{esc(lt)}</td><td class='muted'>{m} min</td>"
                f"<td>{'Free' if f else 'Pro'}</td></tr>"
                for lt, m, f in lessons)
            mod_html.append(f"<h3>{esc(mtitle)} <span class='tag'>{free_m}/{len(lessons)} free</span></h3>"
                            f"<table><tr><th>Lesson</th><th>Length</th><th>Access</th></tr>{rows}</table>")
        body = (f'<nav class="muted"><a href="/courses/">Courses</a> / {esc(title)}</nav>'
                f'<h1>{esc(title)}</h1><p class="muted">{esc(tagline)} '
                f'{len(modules)} modules · {total_lessons} lessons · {free} free.</p>'
                + "".join(mod_html))
        page(f"courses/{slug}/index.html", f"Course — {title}", body,
             f"{title}: {len(modules)} modules, {total_lessons} lessons.",
             jsonld={"@context": "https://schema.org", "@type": "Course", "name": title,
                     "description": tagline, "numberOfItems": total_lessons})
        tracks_out.append({
            "slug": slug, "title": title, "tagline": tagline,
            "modules": [{"title": mt, "lessons": [{"title": lt, "minutes": m, "free": f}
                                                   for lt, m, f in lessons]} for mt, lessons in modules]})
    page("courses/index.html", "Courses",
         f'<h1>Courses</h1><p class="muted">Five sequenced tracks, free lessons marked.</p><div class="cards">{"".join(cards)}</div>',
         "Five course tracks: AI Engineering, AI Research, System Design, Inference Engineering, ML Math.")
    write_json("data/courses.json", {"tracks": tracks_out})
    print(f"[course-architect] tracks={len(COURSES)} lessons={sum(len(l) for _,_,_,ms in COURSES for _,l in ms)}")

if __name__ == "__main__":
    build()
