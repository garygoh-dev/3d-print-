# Rebuild the V2 front

Use Python 3.12 in a virtual environment. Run the commands below from this directory. Keep the [Wire directory](../../wire/) alongside V2. The build imports its catch and end-stop geometry and reads both original gauge meshes. Build outputs stay here, separate from the [saved print](../print/) and [STLs](../stl/).

## Geometry

```sh
python -m pip install -r requirements.txt
python build.py
python layouts.py
```

[case.py](case.py) defines the cabinet and controls. [build.py](build.py) creates the perforations, inlay, tray, stops and two catch heights. It checks the meshes and prints the clearance estimates. The source for the lettering is [badge.py](badge.py). Run it before the build only if you edit the lettering. It regenerates badge.json.

Compare the generated meshes with the archived files using `diff -rq meshes ../stl`. The three-plate layout is in [Marshall-Rituals-P2S.json](Marshall-Rituals-P2S.json).

## Slice

The original build used the [Bambu Studio 02.09.02.65 Linux AppImage](https://github.com/bambulab/BambuStudio/releases/tag/v02.09.02.65) for Ubuntu 24.04 x86-64. Extract the AppImage with its `--appimage-extract` option here so that `squashfs-root/AppRun` exists. The CLI looks for the P2S model identifier under machine_full in its extracted resources.

```sh
profiles_dir=squashfs-root/resources/profiles/BBL
mkdir -p "$profiles_dir/machine_full"
cp "$profiles_dir/machine/Bambu Lab P2S.json" "$profiles_dir/machine_full/"
bash run.sh Marshall-Rituals-P2S final
```

The four [resolved profiles](profiles/) are included. To regenerate them from the same Bambu Studio release, use `python profiles/resolve.py`. It applies the final layer and wall settings for the lettering. The sliced file and the per-plate G-code go into final. The script does not connect to a printer.

## Preview and check

With Blender installed, run these steps after slicing to render the thumbnails, create the two optional first-layer diagrams and check the packaged file.

```sh
blender -b -P render.py -- front 12
blender -b -P render.py -- rear 10
for part in fit 1 2
do
    blender -b -P thumb_render.py -- "$part" 8
done
python trace.py
python validate.py
```

[validate.py](validate.py) checks the printer, materials, plate count, expected layer counts, G-code checksums and model bounds. It adds the preview images and fills in the prime tower footprint and layer height in the preview metadata. It checks that the G-code remains byte-identical to the slicer output. The packaged file is written here. Regenerating the archive may change timestamps and object identifiers. If you change the design, review the validation targets before treating a new slice as equivalent.
