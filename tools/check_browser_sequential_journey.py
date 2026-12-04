"""Exercise the current chapter-order reader in real Chromium at four layouts.

Use --report for JSON evidence and --browser-executable for an installed browser.
Markdown is rendered only in memory. No HTML files are created.
"""
import argparse
import importlib.metadata
import json
from pathlib import Path
import platform
import re
import sys

from check_browser_beginner_journey import (
    click_destination, inspect_page, links, reader_server, require, signature, source_hash,
)
from check_sequential_route import expected_order

ROOT = Path(__file__).resolve().parents[1]


def visible_next(page, identity, record, expected):
    heading = page.locator('[id="' + record['anchor'] + '"]')
    require(heading.count() == 1, (identity, "current heading not unique"))
    panel = heading.locator('xpath=following-sibling::blockquote[1]')
    require(panel.count() == 1, (identity, "missing current navigation panel"))
    primary = panel.locator('strong a[href]')
    require(primary.count() == 1, (identity, "ambiguous primary action"))
    value = primary.evaluate("a=>({label:a.innerText,href:a.href,top:a.getBoundingClientRect().top,bottom:a.getBoundingClientRect().bottom,viewport:innerHeight})")
    require(signature(value['href']) == expected, (identity, "incorrect next action", value))
    require(re.search(r'^Next|Finish', value['label']), (identity, "unclear next label", value))
    require(value['top'] >= -1 and value['bottom'] <= value['viewport'], (identity, "next action outside initial reading view", value))
    return value


def audit(root, executable):
    import markdown
    from playwright.sync_api import sync_playwright
    records = {row['id']: row for row in json.loads((root / 'course-manifest.json').read_bytes())['nodes']}
    sequence = expected_order(records)
    destination = lambda identity: (records[identity]['path'], records[identity]['anchor'])
    result = dict(status='failed', method='Real Chromium keyboard navigation at mobile and desktop widths in light and dark themes. Checks representative chapter-order boundaries, numbered lesson panels, quiz and figure detours, retries and optional paths.', limits='Custom Markdown reader and agent automation. Human beginner and assistive-technology participant testing remain separate work.', versions=dict(python=sys.version, platform=platform.platform(), markdown=importlib.metadata.version('Markdown'), playwright=importlib.metadata.version('playwright')), sources={}, cases=[])
    with reader_server(root, markdown) as base, sync_playwright() as pw:
        launch = dict(headless=True)
        if executable: launch['executable_path'] = str(executable)
        browser = pw.chromium.launch(**launch)
        result['versions']['browser'] = browser.version
        try:
            for width in [390, 1280]:
                for theme in ['light', 'dark']:
                    context = browser.new_context(viewport=dict(width=width, height=900), color_scheme=theme)
                    page = context.new_page()
                    page.set_default_timeout(20000)
                    case = dict(width=width, theme=theme, transitions=[], pages=[], primary_controls=[])
                    result['cases'].append(case)
                    def inspect(path):
                        case['pages'].append(inspect_page(page, root, path, width, theme))
                        result['sources'][path] = source_hash(root, path)
                    def click(target, label=None):
                        case['transitions'].append(click_destination(page, target, label))
                    page.goto(base + 'README.md', wait_until='load')
                    inspect('README.md')
                    first = links(page)[0]
                    require(signature(first['href']) == destination('0') and 'start' in first['label'].lower(), ('wrong README entry', first))
                    click(destination('0'), 'Start')
                    inspect(records['0']['path'])
                    for current in ['0', '0.1', '0.2']:
                        next_id = sequence[sequence.index(current) + 1]
                        case['primary_controls'].append(visible_next(page, current, records[current], destination(next_id)))
                        click(destination(next_id), '^Next')
                        inspect(records[next_id]['path'])
                    # Check the transition to the following chapter and its inverse.
                    last_zero = sequence[sequence.index('1') - 1]
                    click(('docs/course-route.md', 'chapter-00'), 'Course index')
                    inspect('docs/course-route.md')
                    click(destination(last_zero))
                    inspect(records[last_zero]['path'])
                    case['primary_controls'].append(visible_next(page, last_zero, records[last_zero], destination('1')))
                    click(destination('1'), '^Next')
                    inspect(records['1']['path'])
                    click(destination(last_zero), 'Previous')
                    click(destination('1'), '^Next')
                    # Select an image lesson from the complete index and use its detours.
                    click(('docs/course-route.md', 'chapter-01'), 'Course index')
                    click(destination('32.3.1'))
                    inspect(records['32.3.1']['path'])
                    row = records['32.3.1']
                    quiz = (row['path'], row['quiz']['anchor'])
                    click(quiz, 'Jump to practical quiz')
                    top = page.locator('[id="' + row['quiz']['anchor'] + '"]').evaluate('e=>e.getBoundingClientRect().top')
                    require(-2 <= top <= 900, ('quiz jump missed visible destination', top))
                    figures = [item for item in links(page) if 'Open full-size figure' in item['label']]
                    require(len(figures) == 1, ('ambiguous figure control', figures))
                    figure = signature(figures[0]['href'])
                    click(figure, 'Open full-size figure')
                    page.wait_for_function('document.images.length===1 && document.images[0].complete && document.images[0].naturalWidth>0')
                    size = page.locator('img').evaluate('i=>[i.naturalWidth,i.naturalHeight]')
                    require(size == [2240, 1800], ('unexpected reader figure size', size))
                    case['full_size_figure'] = dict(path=figure[0], size=size, sha256=source_hash(root, figure[0]))
                    page.go_back(wait_until='load')
                    require(signature(page.url) == quiz, ('figure return lost quiz location', page.url))
                    click((row['quiz']['retry_path'], ''), 'Fresh retry')
                    inspect(row['quiz']['retry_path'])
                    click(destination('32.3.1'), 'Back to lesson|Return to')
                    click(('docs/course-route.md', 'chapter-32'), 'Course index')
                    click(destination('33.1.st01'))
                    inspect(records['33.1.st01']['path'])
                    next_id = sequence[sequence.index('33.1.st01') + 1]
                    case['primary_controls'].append(visible_next(page, '33.1.st01', records['33.1.st01'], destination(next_id)))
                    # Verify the final route destination and explicit finish.
                    click(('docs/course-route.md', 'chapter-33'), 'Course index')
                    click(destination(sequence[-1]))
                    inspect(records[sequence[-1]]['path'])
                    final = ('docs/course-complete.md', '')
                    case['primary_controls'].append(visible_next(page, sequence[-1], records[sequence[-1]], final))
                    click(final, 'Finish')
                    inspect(final[0])
                    # Inspect the optional path instructions and purpose-specific page design.
                    for path in ['docs/beginner-route.md', 'docs/learning-paths.md', 'docs/reading-guide.md']:
                        page.goto(base + path, wait_until='load')
                        inspect(path)
                    labels = page.locator('blockquote.callout').count()
                    require(labels > 0, 'reader did not render semantic callouts')
                    case['status'] = 'passed'
                    context.close()
        finally:
            browser.close()
    result['status'] = 'passed'
    result['summary'] = dict(viewport_theme_cases=len(result['cases']), measured_pages=sum(len(c['pages']) for c in result['cases']), actual_link_activations=sum(len(c['transitions']) for c in result['cases']), main_route_start='0', main_route_finish=sequence[-1], chapter_boundary_and_inverse=True, quiz_jump=True, full_size_figure_and_return=True, exact_retry_return=True, optional_path_instructions=True)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--browser-executable', type=Path)
    parser.add_argument('--report', type=Path, required=True)
    args = parser.parse_args()
    try:
        result = audit(args.root.resolve(), args.browser_executable)
    except Exception as error:
        result = dict(status='failed', error=dict(type=type(error).__name__, detail=str(error)))
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({key: value for key, value in result.items() if key not in ['cases', 'sources']}, ensure_ascii=False))
    raise SystemExit(result['status'] != 'passed')
