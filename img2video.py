import cv2
import os
import argparse


def get_images_sorted(input_dir, sort_mode):
    exts = (".bmp", ".png", ".jpg", ".jpeg")

    files = [f for f in os.listdir(input_dir) if f.lower().endswith(exts)]

    if not files:
        raise ValueError("画像ファイルが見つかりません")

    if sort_mode == "name":
        files.sort()

    elif sort_mode == "mtime":
        files.sort(key=lambda x: os.path.getmtime(os.path.join(input_dir, x)))

    elif sort_mode == "ctime":
        files.sort(key=lambda x: os.path.getctime(os.path.join(input_dir, x)))

    else:
        raise ValueError("sort_mode は name / mtime / ctime のいずれか")

    return files


def images_to_video(input_dir, output_file, fps, sort_mode):
    images = get_images_sorted(input_dir, sort_mode)

    first_path = os.path.join(input_dir, images[0])
    frame = cv2.imread(first_path)

    if frame is None:
        raise ValueError(f"読み込み失敗: {first_path}")

    height, width = frame.shape[:2]

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    video = cv2.VideoWriter(output_file, fourcc, fps, (width, height))

    for img_name in images:
        path = os.path.join(input_dir, img_name)
        frame = cv2.imread(path)

        if frame is None:
            print(f"スキップ: {path}")
            continue

        if frame.shape[:2] != (height, width):
            frame = cv2.resize(frame, (width, height))

        video.write(frame)

    video.release()
    print(f"動画作成完了: {output_file}")


def main():
    parser = argparse.ArgumentParser(description="画像ファイルから動画を生成")

    parser.add_argument(
        "-i", "--input",
        required=True,
        help="画像フォルダパス"
    )

    parser.add_argument(
        "-o", "--output",
        default="output.mp4",
        help="出力動画ファイル（例: output.mp4）"
    )

    parser.add_argument(
        "--fps",
        type=int,
        default=30,
        help="フレームレート（デフォルト: 30）"
    )

    parser.add_argument(
        "--sort",
        choices=["name", "mtime", "ctime"],
        default="name",
        help="ソート方法（name / mtime / ctime）"
    )

    args = parser.parse_args()

    images_to_video(
        input_dir=args.input,
        output_file=args.output,
        fps=args.fps,
        sort_mode=args.sort
    )


if __name__ == "__main__":
    main()