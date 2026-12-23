"""Shared canvas sizes for the opening and episode."""
from argparse import ArgumentParser
from pathlib import Path

SIZES = {720: 1280, 2160: 3840, 2190: 3894}
FINAL_HEIGHT = 2160

def settings(episode=False):
    parser = ArgumentParser()
    parser.add_argument('--gemini', action='store_true', help='Use cached Gemini takes and record missing lines')
    parser.add_argument('--height', type=int, choices=SIZES, help='Output height in pixels')
    if episode:
        parser.add_argument('--check', action='store_true')
        parser.add_argument('--time', action='store_true')
    args = parser.parse_args()
    height = args.height or (FINAL_HEIGHT if args.gemini else 720)
    width = SIZES[height]
    name = 'Astra_Opening_Gemini' if args.gemini else 'Astra_Opening_v4'
    suffix = '' if height == 720 else f'_{height}p'
    print(f'Canvas {width}x{height}, 24 fps, {"Gemini" if args.gemini else "offline"}', flush=True)
    return args, width, height, Path(name + suffix + '.mp4')
