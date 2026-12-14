# Southeast Asia and Myanmar: Tectonic Evolution

Two short animated introductions to the tectonic history of Southeast Asia and Myanmar, combining modern maps with schematic diagrams of plate motion, collision, seafloor spreading, and faulting.

## Watch

- [Southeast Asia in motion](Southeast-Asia.mp4) follows selected events from approximately 45 million years ago to the present, including Borneo's rotation, the opening of the South China Sea, and convergence near Java and Timor.
- [Myanmar in motion](Myanmar.mp4) follows selected stages from approximately 95 million years ago to the present, including the West Burma Terrane, the Indo-Burman Ranges, the Andaman Sea, and the Sagaing Fault.

The maps use present-day coastlines and borders to locate areas discussed; they are not reconstructions of ancient geography. Diagrams simplify geology and are not to scale. Dates, motions, and early reconstructions have uncertainties, and some interpretations remain debated. **Ma** means million years ago; video chapter durations do not represent elapsed geological time.

## Sources and viewing guides

The accompanying guides provide chapter timestamps, references, and important qualifications:

- [Southeast Asia sources](Sources.md)
- [Myanmar sources](Myanmar-sources.md)

Coastlines and borders come from [Natural Earth](https://www.naturalearthdata.com/). Consult the original sources for the evidence and limitations behind each reconstruction.

## Project files

| File | Purpose |
| --- | --- |
| `Southeast-Asia.mp4`, `Myanmar.mp4` | Finished animations |
| `movie.py` | Southeast Asia animation renderer |
| `myanmar.py` | Myanmar animation renderer |
| `prepare_map.py` | Prepares the Southeast Asia land geometry used by `movie.py` |
| `Sources.md`, `Myanmar-sources.md` | Chapter guides and references |
| `requirements.txt` | Python dependencies for rendering |

## Recreate the animations

The existing scripts assume **Linux** paths. On Windows, use a Linux environment such as WSL. Rendering requires Python 3.9 or later, DejaVu Sans regular and bold fonts at `/usr/share/fonts/truetype/dejavu/`, and a writable `/tmp` directory. `imageio-ffmpeg` supplies or locates an FFmpeg executable; a system installation may be needed on platforms without a bundled executable.

1. Install the Python dependencies in a virtual environment:

   ```sh
   python3 -m venv .venv
   . .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

2. Download and extract these **1:10m** Natural Earth datasets, including the `.shp`, `.shx`, and `.dbf` files, into the paths below:

   - [Coastline](https://www.naturalearthdata.com/downloads/10m-physical-vectors/10m-coastline/): `~/.local/share/cartopy/shapefiles/natural_earth/physical/ne_10m_coastline.shp`
   - [Admin 0 boundary lines](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-boundary-lines/): `~/.local/share/cartopy/shapefiles/natural_earth/cultural/ne_10m_admin_0_boundary_lines_land.shp`

   The Southeast Asia renderer requires the coastline; the Myanmar renderer requires both datasets.

3. Generate the Southeast Asia map data and render the videos:

   ```sh
   python prepare_map.py
   python movie.py
   python myanmar.py
   ```

   `prepare_map.py` writes `/tmp/land`. Rendering overwrites the corresponding MP4 in the current directory and may take some time. The videos are rendered at 1280 × 720 pixels and 24 frames per second.

For quick visual checks instead of full video renders, run `python movie.py test` (after `prepare_map.py`) and/or `python myanmar.py test`. These write contact sheets to `/tmp/test.jpg` and `/tmp/mm.jpg`, respectively.
