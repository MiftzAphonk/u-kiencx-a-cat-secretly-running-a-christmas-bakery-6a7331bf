"""Copy the committed entry.png to /output/entry.png (the judged picture).

draw.py renders the picture: a chef-hatted cat caught running the Midnight
Paw Bakery at 2 a.m. — shushing the viewer, tray of gingerbread in paw,
CLOSED sign up, oven glowing, snow falling outside.
"""
import os, shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

def main():
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print(dst, os.path.getsize(dst), "bytes")

if __name__ == "__main__":
    main()
