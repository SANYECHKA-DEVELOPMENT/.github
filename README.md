# The page of SANYECHKA DEVELOPMENT

`profile/README.md` is what GitHub shows on the page of the group. `avatar.png` is its picture.

The picture and the banner show Sanyechka, a boy who likes bows, in a scene of a visual novel; the banner moves. Both are drawn by `tools/draw.py` with letters from IBM Plex Sans (SIL OFL 1.1), as curves:

```sh
python3 tools/draw.py <folder with the IBM Plex fonts> tools profile
```

`avatar.png` and `profile/banner.png`, a still of the banner for where nothing moves, are made from them:

```sh
rsvg-convert -w 1000 profile/avatar.svg -o avatar.png
rsvg-convert -w 2560 profile/banner.svg -o profile/banner.png
```
