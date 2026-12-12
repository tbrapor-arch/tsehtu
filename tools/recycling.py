"""Measure dialogue reuse by dictionary ID across built courses.

python tools/recycling.py . ../Hkka ../pyue ../sy-zy > recycling.csv

Each row describes a vocabulary introduction. Windows count subsequent lessons
in the same course, including reviews. Blank window cells mean insufficient
follow-up. Hakka uses the Sixian track, present throughout both courses.
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path


def lessons(root):
    page = (root / 'app/dist/index.html').read_text(encoding='utf-8')
    for marker in ('id="app-data">', 'const DATA = {'):
        if marker in page:
            start = page.index('{', page.index(marker))
            return json.JSONDecoder().raw_decode(page, start)[0]['lessons']
    raise ValueError(f'No embedded course data in {root}')


def dialogue_ids(lesson):
    for line in lesson['lines']:
        tokens = line['sx']['t'] if 'sx' in line else line['tokens']
        for token in tokens:
            word = token.get('w')
            if word and word.get('id'):
                yield word['id']


def rows(course):
    contexts = defaultdict(list)
    for position, lesson in enumerate(course):
        for key in set(dialogue_ids(lesson)):
            contexts[key].append(position)
    for position, lesson in enumerate(course):
        for word in lesson.get('words', lesson.get('new_words', [])):
            key = word if isinstance(word, str) else word.get('sx', word).get('id')
            if not key:
                continue
            hits = contexts[key]
            later = [i for i in hits if i > position]
            counts = [sum(i <= position + window for i in later)
                      if position + window < len(course) else None for window in (7, 21)]
            yield [lesson['id'], key, int(position in hits), course[hits[0]]['id'] if hits else None,
                   course[later[0]]['id'] if later else None, *counts, len(hits)]


def main(roots):
    output = csv.writer(sys.stdout)
    output.writerow(['app', 'section', 'introduced', 'id', 'in_dialogue', 'first_seen',
                     'next_seen', 'next_7_lessons', 'next_21_lessons', 'distinct_lessons'])
    for root in roots:
        sections = defaultdict(list)
        for lesson in lessons(root):
            section = (lesson['id'] - 1) // 100
            sections[section].append(lesson)
        for section, course in sections.items():
            for record in rows(course):
                output.writerow([root.resolve().name, section + 1, *record])


if __name__ == '__main__':
    main(map(Path, sys.argv[1:] or ['.']))
