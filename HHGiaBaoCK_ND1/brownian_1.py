"""
Mô phỏng chuyển động Brown 3D của 5 hạt bụi trong hộp kín.

Yêu cầu :
    pip install numpy matplotlib

Cần cài đặt FFmpeg và đảm bảo lệnh `ffmpeg` có trong PATH để xuất MP4.

Chạy :
    python brownian.py

Tùy chọn :
    python brownian.py --output brownian_motion.mp4
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401


# Tham số mô phỏng
N_PARTICLES = 1 # Số hạt bụi
BOX_SIZE = 10.0 # Kích thước hộp
N_FRAMES = 1350 # Khung hình
FPS = 15 # Tốc độ khung hình

DIFFUSION_COEFFICIENT = 0.25  # D : hệ số khuếch tán (đơn vị mô phỏng)
DT = 0.02                     # Bước thời gian mô phỏng
RANDOM_SEED = 42              # Cố định để tái lập kết quả

FIGURE_SIZE = (13, 7.5)
OUTPUT_DPI = 110


def reflect_at_walls(values: np.ndarray, box_size: float) -> np.ndarray:
    """
    Phản xạ tọa độ trong khỏang [0, box_size].

    Phép gấp khúc này xử lý được cả trường hợp một bước di chuyển
    vượt qua biến nhiều lần.
    """
    period = 2.0 * box_size
    folded = np.mod(values, period)
    return np.where(folded <= box_size, folded, period - folded)


def simulate_brownian_motion() -> np.ndarray:
    """
    Sinh quỹ đạo Brown 3D cho tất cả các hạt bụi.

    Trả về mảng có kích thước :
        (N_FRAMES, N_PARTICLES, 3)

    Chỉ số cuối cùng lần lượt là x, y, z.
    """
    rng = np.random.default_rng(RANDOM_SEED)

    # Khởi tạo các hạt ngay trong hộp, tránh đặt lên thành hộp
    positions = np.empty((N_FRAMES, N_PARTICLES, 3), dtype=float)
    positions[0] = rng.uniform(
        low=0.1 * BOX_SIZE,
        high=0.9 * BOX_SIZE,
        size=(N_PARTICLES, 3),
    )

    # Độ lệch chuẩn của mỗi thành phần bước Brown
    sigma = np.sqrt(2.0 * DIFFUSION_COEFFICIENT * DT)

    for frame in range(1, N_FRAMES):
        random_steps = rng.normal(
            loc=0.0,
            scale=sigma,
            size=(N_PARTICLES, 3),
        )
        proposed_positions = positions[frame - 1] + random_steps

        # Phản xạ độc lập trên ba trục X, Y, Z
        positions[frame] = reflect_at_walls(
            proposed_positions,
            BOX_SIZE,
        )

    # Kiểm tra điều kiện biến trước khi tạo Animation
    if np.any(positions < 0.0) or np.any(positions > BOX_SIZE):
        raise RuntimeError("Lỗi : có hạt bụi nằm ngoài hộp kín mô phỏng.")

    return positions


def draw_cube_edges(ax, size: float) -> None:
    """Vẽ 12 cạnh của hộp lập phương."""
    corners = np.array([
        [0, 0, 0], [size, 0, 0],
        [size, size, 0], [0, size, 0],
        [0, 0, size], [size, 0, size],
        [size, size, size], [0, size, size],
    ], dtype=float)

    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7),
    ]

    for start, end in edges:
        p1 = corners[start]
        p2 = corners[end]
        ax.plot(
            [p1[0], p2[0]],
            [p1[1], p2[1]],
            [p1[2], p2[2]],
            color="dimgray",
            linewidth=1.0,
            alpha=0.8,
        )


def create_animation(positions: np.ndarray, output_file: Path) -> None:
    """Tạo bố cục 3D cùng ba hình chiếu và xuất video MP4."""
    colors = plt.get_cmap("turbo")(np.linspace(0.03, 0.97, N_PARTICLES))

    fig = plt.figure(figsize=FIGURE_SIZE, constrained_layout=True)
    grid = fig.add_gridspec(
        nrows=3,
        ncols=2,
        width_ratios=[1.65, 1.0],
        height_ratios=[1, 1, 1],
    )

    ax3d = fig.add_subplot(grid[:, 0], projection="3d")
    ax_xy = fig.add_subplot(grid[0, 1])
    ax_yz = fig.add_subplot(grid[1, 1])
    ax_xz = fig.add_subplot(grid[2, 1])

    fig.suptitle(
        "MÔ PHỎNG CHUYỂN ĐỘNG BROWN CỦA CÁC HẠT BỤI",
        fontsize=15,
        fontweight="bold",
    )

    # Dựng khung 3D
    draw_cube_edges(ax3d, BOX_SIZE)
    ax3d.set_xlim(0, BOX_SIZE)
    ax3d.set_ylim(0, BOX_SIZE)
    ax3d.set_zlim(0, BOX_SIZE)
    ax3d.set_xlabel("X")
    ax3d.set_ylabel("Y")
    ax3d.set_zlabel("Z")
    ax3d.set_box_aspect((1, 1, 1))
    ax3d.view_init(elev=24, azim=-58)

    # Màu nền các mặt hộp để dễ quan sát
    ax3d.xaxis.pane.set_facecolor((0.88, 0.90, 0.93, 0.22))
    ax3d.yaxis.pane.set_facecolor((0.88, 0.90, 0.93, 0.22))
    ax3d.zaxis.pane.set_facecolor((0.88, 0.90, 0.93, 0.22))
    ax3d.grid(True, alpha=0.25)

    # Ba khung hình chiếu
    projection_axes = [
        (ax_xy, 0, 1, "XY", "X", "Y"),
        (ax_yz, 1, 2, "YZ", "Y", "Z"),
        (ax_xz, 0, 2, "XZ", "X", "Z"),
    ]

    for ax, _, _, title, xlabel, ylabel in projection_axes:
        ax.set_xlim(0, BOX_SIZE)
        ax.set_ylim(0, BOX_SIZE)
        ax.set_aspect("equal", adjustable="box")
        ax.set_title(title, fontsize=10)
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        ax.grid(True, linestyle=":", alpha=0.55)
        ax.set_xticks(np.arange(0, BOX_SIZE + 0.1, 2))
        ax.set_yticks(np.arange(0, BOX_SIZE + 0.1, 2))

    # Các đối tượng cập nhật
    scatter3d = ax3d.scatter(
        positions[0, :, 0],
        positions[0, :, 1],
        positions[0, :, 2],
        c=colors,
        s=34,
        depthshade=True,
    )

    lines3d = []
    for i in range(N_PARTICLES):
        line, = ax3d.plot(
            [positions[0, i, 0]],
            [positions[0, i, 1]],
            [positions[0, i, 2]],
            color=colors[i],
            linewidth=1.4,
            alpha=0.8,
        )
        lines3d.append(line)

    projection_artists = []
    for ax, x_index, y_index, _, _, _ in projection_axes:
        scatter = ax.scatter(
            positions[0, :, x_index],
            positions[0, :, y_index],
            c=colors,
            s=20,
            alpha=0.9,
        )
        lines = []
        for i in range(N_PARTICLES):
            line, = ax.plot(
                [positions[0, i, x_index]],
                [positions[0, i, y_index]],
                color=colors[i],
                linewidth=1.0,
                alpha=0.75,
            )
            lines.append(line)
        projection_artists.append((scatter, lines, x_index, y_index))

    time_text = fig.text(
        0.52, 0.015, "Thời gian mô phỏng : 0.00",
        ha="center", fontsize=10,
    )

    def update(frame: int):
        """Cập nhật vị trí và toàn bộ quỹ đạo đến khung hình hiện tại."""
        current = positions[frame]

        # Cập nhật các hạt trong khung 3D
        scatter3d._offsets3d = (
            current[:, 0],
            current[:, 1],
            current[:, 2],
        )

        # Hiển thị toàn bộ đường đi từ frame 0 đến frame hiện tại
        for i, line in enumerate(lines3d):
            path = positions[: frame + 1, i, :]
            line.set_data_3d(path[:, 0], path[:, 1], path[:, 2])

        # Cập nhật ba hình chiếu
        for scatter, lines, x_index, y_index in projection_artists:
            scatter.set_offsets(current[:, [x_index, y_index]])

            for i, line in enumerate(lines):
                path = positions[: frame + 1, i, :]
                line.set_data(path[:, x_index], path[:, y_index])

        time_text.set_text(
            f"Thời gian mô phỏng : {frame * DT:.2f} (đơn vị thời gian)"
        )

        return [scatter3d, *lines3d, time_text]

    animation = FuncAnimation(
        fig,
        update,
        frames=N_FRAMES,
        interval=1000 / FPS,
        blit=False,
        repeat=False,
        cache_frame_data=False,
    )

    writer = FFMpegWriter(
        fps=FPS,
        codec="h264",
        bitrate=3500,
        metadata={
            "title": "Mô phỏng chuyển động Brown 3D",
            "artist": "Tiểu luận KTHP Python Nâng Cao",
        },
    )

    print(f"Đang xuất video : {output_file}")
    animation.save(
        str(output_file),
        writer=writer,
        dpi=OUTPUT_DPI,
        progress_callback=lambda current, total: (
            print(f"\rTiến độ : {current + 1}/{total} khung hình ", end="")
            if current % 50 == 0 or current + 1 == total
            else None
        ),
    )
    print("\nĐã xuất video thành công.")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Mô phỏng chuyển động Brown 3D của các hạt bụi."
    )
    parser.add_argument(
        "--output",
        type=str,
        default="brownian_vid.mp4",
        help="Tên tệp video MP4 đầu ra.",
    )
    args = parser.parse_args()

    if shutil.which("ffmpeg") is None:
        raise SystemExit(
            "Không tìm thấy FFmpeg. Hãy cài đặt FFmpeg và thêm vào PATH "
            "trước khi xuất video MP4."
        )

    output_file = Path(args.output).expanduser().resolve()

    print("Đang mô phỏng chuyển động Brown...")
    positions = simulate_brownian_motion()

    print(f"Số hạt bụi : {N_PARTICLES}")
    print(f"Số khung hình : {N_FRAMES}")
    print(f"FPS : {FPS}")
    print(f"Thời lượng video dự kiến : {N_FRAMES / FPS:.0f} giây")
    print(
        "Kiểm tra miền tọa độ : "
        f"x=[{positions[:, :, 0].min():.3f}, {positions[:, :, 0].max():.3f}], "
        f"y=[{positions[:, :, 1].min():.3f}, {positions[:, :, 1].max():.3f}], "
        f"z=[{positions[:, :, 2].min():.3f}, {positions[:, :, 2].max():.3f}]"
    )

    create_animation(positions, output_file)


if __name__ == "__main__":
    main()