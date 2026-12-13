# Fire

A small collection of Python graphics experiments built with Pygame and the
wgpu ecosystem.

The primary demo, `main.py`, renders an animated 2D fire effect from a
block-based heat simulation. The project also contains `main_gfx.py`, an
initial graphics example using pygfx, rendercanvas, and wgpu.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)
- A graphics environment and drivers compatible with Pygame and wgpu

## Run the Pygame fire demo

```bash
uv run main.py
```

The simulation opens an 800 x 800 window at 20 FPS.

### Controls

- Drag the mouse while holding a button to change wind and color decay.
- Press **Left** or **Right** to adjust horizontal randomness.
- Press **Up** or **Down** to adjust vertical randomness.
- Press **Escape** or close the window to exit.

The current wind, decay, and randomness values are displayed in the window.

## Run the graphics example

```bash
uv run main_gfx.py
```

This entry point starts a wgpu-backed render canvas.

## Project structure

```text
main.py          Pygame fire simulation
main_gfx.py      pygfx/rendercanvas/wgpu example
src/fire/        Installable Python package
pyproject.toml   Project metadata and dependencies
```
