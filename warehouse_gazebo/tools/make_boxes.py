racks = [(-2.2, -1.15), (0, -1.15), (2.2, -1.15),
         (-2.2, 1.15), (0, 1.15), (2.2, 1.15)]
shelf_z = [0.15, 0.45, 0.75]
x_offsets = [-0.6, 0, 0.6]

for r, (rx, ry) in enumerate(racks, start=1):
    for s, z in enumerate(shelf_z, start=1):
        for i, off in enumerate(x_offsets, start=1):
            x = rx + off
            y = ry
            name = f"box_r{r}_s{s}_{i}"
            print(
                f"<include><uri>model://box</uri><name>{name}</name>"
                f"<pose>{round(x, 2)} {round(y, 2)} {z} 0 0 0</pose></include>"
            )
