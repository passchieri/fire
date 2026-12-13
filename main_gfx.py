import pygfx as gfx
from rendercanvas.auto import RenderCanvas, loop
import wgpu

canvas = RenderCanvas(title="a wgpu example")
# Create a canvas + renderer
renderer = gfx.renderers.WgpuRenderer(canvas)

adapter = wgpu.gpu.request_adapter_sync(power_preference="high-performance")
device = adapter.request_device_sync()

present_context = canvas.get_wgpu_context()
render_texture_format = present_context.get_preferred_format(device.adapter)
present_context.configure(device=device, format=render_texture_format)


def draw_frame():

    # We'll record commands that we do on a render pass object
    command_encoder = device.create_command_encoder()
    current_texture_view = present_context.get_current_texture()
    render_pass = command_encoder.begin_render_pass(
        color_attachments=[
            {
                "view": current_texture_view,
                "resolve_target": None,
                "clear_value": (1, 1, 1, 1),
                "load_op": wgpu.LoadOp.clear,
                "store_op": wgpu.StoreOp.store,
            }
        ],
    )

    # Perform commands, something like ...
    render_pass.set_pipeline(...)
    render_pass.set_index_buffer(...)
    render_pass.set_vertex_buffer(...)
    render_pass.set_bind_group(...)
    render_pass.draw_indexed(...)

    # When done, submit the commands to the device queue.
    render_pass.end()
    device.queue.submit([command_encoder.finish()])

    # You can request a new draw when you know something has changed.
    canvas.request_draw()

    # Alternatively you can tell the canvas to draw continuously with
    # canvas = RenderCanvas(update_mode='continuous')

def main():
    canvas.request_draw(draw_frame)
    loop.run()

if __name__ == "__main__":
    main()
