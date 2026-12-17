racks = [(-2.2, -1.15), (0, -1.15), (2.2, -1.15),
         (-2.2, 1.15), (0, 1.15), (2.2, 1.15)]
shelf_z = [0.15, 0.45, 0.75]
x_offsets = [-0.6, 0, 0.6]

for r, (rx, ry) in enumerate(racks, start=1):
    for s, z in enumerate(shelf_z, start=1):
        for i, off in enumerate(x_offsets, start=1):
            x = rx + off
            marker_id = (r - 1) * 9 + (s - 1) * 3 + (i - 1)
            y = ry + 0.127 if ry < 0 else ry - 0.127
            yaw = 0 if ry < 0 else 3.14159
            print(f'''<model name="tag_{marker_id:02d}">
  <static>true</static>
  <pose>{round(x, 2)} {round(y, 3)} {round(z + 0.1, 2)} 0 0 {yaw}</pose>
  <link name="link">
    <visual name="visual">
      <geometry><box><size>0.18 0.002 0.18</size></box></geometry>
      <material>
        <ambient>1 1 1 1</ambient>
        <diffuse>1 1 1 1</diffuse>
        <pbr><metal>
          <albedo_map>model://box/materials/textures/marker_{marker_id:02d}.png</albedo_map>
        </metal></pbr>
      </material>
    </visual>
  </link>
</model>''')
