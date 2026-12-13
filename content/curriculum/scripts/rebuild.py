"""Regenerate documented curriculum outputs; never downloads external resources."""
from author_python import author
from register_authored import register
from build_projects import build_projects
from build_assessments import build as build_assessments
from build_catalog import ROOT
from sync_lesson_prerequisites import sync
from register_drafts import register_drafts
from publish_advanced import publish
from register_capstones import register_capstones
from lesson_upgrade_tools import restore_sources,refresh_examples


def rebuild():
    from staged_content_guard import verify
    if verify(ROOT):
        return  # Immutable approved snapshot: validate rather than regenerate.
    author()
    restore_sources()
    register()
    build_projects()
    build_assessments()
    sync()
    register_drafts()
    publish()
    register_capstones()
    refresh_examples()
    from validate_interactions import build_tracker
    build_tracker()
    # Normalize a previously verified cache without changing its observations.
    videos = ROOT/'references'/'campusx.json'
    if videos.exists():
        videos.write_text(videos.read_text(encoding='utf-8'),encoding='utf-8',newline='\n')


if __name__ == '__main__':
    rebuild()
    print('Regenerated catalog, lessons, assessments and project briefs.')
