"""Check authored paired figures in memory; no published PNGs are modified.

Optional --report writes JSON. Text bounding boxes detect canvas clipping, not
all possible overlaps. Independent contact-sheet inspection remains necessary.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw
import rebuild_authored_figures as render


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    root = render.ROOT
    original = ImageDraw.ImageDraw.text
    state = {'id': None}
    boxes, outside, records = {}, [], []

    def checked_text(draw, xy, text, *pos, **kwargs):
        measure = {key: value for key, value in kwargs.items() if key not in {'fill', 'stroke_fill', 'embedded_color'}}
        bbox = draw.textbbox(xy, text, *pos, **measure)
        boxes[state['id']] = boxes.get(state['id'], 0) + 1
        width, height = draw._image.size
        if bbox[0] < 0 or bbox[1] < 0 or bbox[2] > width or bbox[3] > height:
            outside.append({'id': state['id'], 'text': text, 'bbox': bbox,
                            'canvas': [width, height]})
        return original(draw, xy, text, *pos, **kwargs)

    rows = json.loads((root / 'evidence/visual-refresh/specs.json').read_bytes())['pairs']
    ImageDraw.ImageDraw.text = checked_text
    try:
        for row in rows:
            if row['kind'] == 'native-plot-root-owned':
                continue
            state['id'] = row['id']
            generated, _ = render.RENDERERS[row['kind']](row)
            path = root / row['image']
            raw = path.read_bytes()
            with Image.open(path) as published:
                same = published.size == generated.size and ImageChops.difference(
                    published.convert('RGB'), generated.convert('RGB')).getbbox() is None
            buffer = io.BytesIO()
            generated.save(buffer, format='PNG', optimize=True)
            records.append({'id': row['id'], 'image': row['image'],
                            'image_sha256': hashlib.sha256(raw).hexdigest(),
                            'pixels_equal': same, 'png_bytes_equal': raw == buffer.getvalue()})
    finally:
        ImageDraw.ImageDraw.text = original
    failures = [r['id'] for r in records if not r['pixels_equal']]
    result = {'status': 'passed' if not outside and not failures else 'failed',
              'images': len(records), 'drawn_text_boxes': sum(boxes.values()),
              'text_bounds_outside_canvas': outside, 'per_image_text_boxes': boxes,
              'pixel_regeneration_failures': failures,
              'scope': 'Actual text ink bounding boxes and in-memory image comparison; independent qualitative contact-sheet review required for semantic readability.',
              'records': records}
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({key: result[key] for key in ['status', 'images', 'drawn_text_boxes',
                                                'text_bounds_outside_canvas', 'pixel_regeneration_failures']}))
    raise SystemExit(0 if result['status'] == 'passed' else 1)


if __name__ == '__main__':
    main()
