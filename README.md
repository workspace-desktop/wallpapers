# Wallpapers for Workspace

The photos that the desktop [Workspace](https://github.com/workspace-desktop/workspace) shows
until you pick your own. They are an extra package, `workspace-wallpapers`. Workspace runs
without it and then shows your accent color.

## The photos

| Photo | File | By | Licence |
| --- | --- | --- | --- |
| Leaves, the default in light mode | `leaves.jpg` | cadenwolfgang | CC BY 4.0 |
| Rain at night, the default in dark mode | `rain-at-night.jpg` | cadenwolfgang | CC BY 4.0 |
| Billiard ball | `billiard-ball.jpg` | cadenwolfgang | CC BY 4.0 |
| Heliconia | `heliconia.jpg` | cadenwolfgang | CC BY 4.0 |
| Red moth | `red-moth.jpg` | cadenwolfgang | CC BY 4.0 |

You find cadenwolfgang at [wuffler.neocities.org](https://wuffler.neocities.org) and
[@cadenwolfgang@furry.engineer](https://furry.engineer/@cadenwolfgang).

You may use, change and share the photos if you name the photographer. Every file has the
name, the links and the licence inside. The full licence is in [LICENSE](LICENSE). The
scripts and package recipes are [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

## Add a picture

Photos, drawings, 3D renders and shaders are all welcome, as long as the result is one still
picture. We do not take pictures made by AI.

**[Offer your picture here](https://github.com/workspace-desktop/wallpapers/discussions/new?category=show-and-tell).**
You need a GitHub account. Drop the picture into the form and answer a few questions. We do
the rest and answer there.

- It has to be your own work, or the person who made it has to agree in public. A comment from
  them is enough. So is a page of theirs that shows the picture with its licence. "I found it
  on the internet" is not.
- The licence is CC BY 4.0 or CC0 1.0. Both let everybody use, change and sell the picture.
- It is a JPEG or a PNG that is at least 3840 pixels wide.

Before a picture gets in, we look for it with an image search. If we are not sure who made it,
we ask for proof: another photo from the same moment, a sketch, or the project file. If we
still are not sure, it stays out.

Is a picture of yours in here without your permission? Write to the address on
[workspacedesktop.org/impressum](https://workspacedesktop.org/impressum) and we take it out.

### With a pull request

If you know Git, you can add the picture yourself. The form in the pull request asks the same
questions.

1. Add an entry to `photos/wallpapers.json`. `original` is the name of your file. `url` is the
   link in the credits, leave it out if you want none.
2. Run `tools/build.py FOLDER_WITH_ORIGINALS NAME`, with the file name without `.jpg`. It
   scales the picture to 3840 pixels, removes what a camera wrote into it, such as the place,
   and adds the credits. It needs Pillow.
3. Add a row to the table above. Do not add the original.

Keep the names of files that were in a release. Somebody may have picked one, and Workspace
remembers the path.

## Make your own package

Workspace looks for any package that puts a folder with a `wallpapers.json` in
`/usr/share/workspace/wallpapers`. A distribution can ship its own pictures that way and
make them the default. The format is described in
[docs/wallpapers.md](https://github.com/workspace-desktop/workspace/blob/develop/docs/wallpapers.md).

## Releases

A version is a tag, such as `v1`. Silas approves it first, see [AGENTS.md](AGENTS.md#releases).
`packaging/obs/prepare.sh VERSION OUT_DIR` makes the source
package for the openSUSE Build Service from the current commit.
