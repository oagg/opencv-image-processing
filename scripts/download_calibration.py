"""Explicitly download optional OpenCV 4.12.0 calibration samples and notices."""
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'img' / 'calibracion'
BASE = 'https://raw.githubusercontent.com/opencv/opencv/4.12.0/'
INDICES = ['01', '02', '03', '04', '05', '06', '07', '08', '09', '11', '12', '13', '14']


def download(relative, target):
    if target.exists():
        print(f'Exists: {target.name}')
        return
    with urllib.request.urlopen(BASE + relative, timeout=30) as response:
        data = response.read()
    # Atomic write prevents a partial file from being treated as an existing sample.
    temporary = target.with_suffix(target.suffix + '.part')
    temporary.write_bytes(data)
    temporary.replace(target)
    print(f'Downloaded: {target.name}')


if __name__ == '__main__':
    DEST.mkdir(parents=True, exist_ok=True)
    download('LICENSE', DEST / 'OPENCV_LICENSE.txt')
    for index in INDICES:
        name = f'left{index}.jpg'
        download('samples/data/' + name, DEST / name)
    (DEST / 'SOURCE.txt').write_text(
        'OpenCV 4.12.0 samples/data/left*.jpg\n'
        'https://github.com/opencv/opencv/tree/4.12.0/samples/data\n'
        'Third-party samples; not photographs by the project author.\n', encoding='utf-8')
