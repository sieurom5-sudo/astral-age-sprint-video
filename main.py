"""Astral Age Sprint entrypoint: hands the keyframes sheet to /output/entry.png.

Copies keyframes.jpg (the 8-still sheet extracted from video.mp4) to the
grader's output directory and prints its path. Runs in the make.fun sandbox
(standard library only, no network).
"""
import os
import shutil

out = os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'), 'entry.png')
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keyframes.jpg')
shutil.copyfile(src, out)
print(out)
