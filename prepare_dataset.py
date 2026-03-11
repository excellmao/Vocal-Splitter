import os
import musdb
import soundfile as sf
from tqdm import tqdm


def prepare_vocal_remover_dataset(musdb_root, output_dir, subset='train'):
    """
    Hàm bóc tách MUSDB18 thành cấu trúc thư mục cho vocal-remover.

    Args:
        musdb_root (str): Đường dẫn tới thư mục chứa dataset MUSDB18 đã tải về.
        output_dir (str): Tên thư mục đầu ra (ví dụ: 'my_dataset').
        subset (str): 'train' hoặc 'test'.
    """
    # 1. Tạo cấu trúc thư mục đích
    mix_dir = os.path.join(output_dir, 'mixtures')
    inst_dir = os.path.join(output_dir, 'instruments')

    os.makedirs(mix_dir, exist_ok=True)
    os.makedirs(inst_dir, exist_ok=True)

    # 2. Khởi tạo database MUSDB
    print(f"Đang đọc database MUSDB18 từ: {musdb_root} (Subset: {subset})")
    try:
        # is_wav=False nếu bạn tải bản gốc (.mp4 stems). Đổi thành True nếu tải bản MUSDB18-HQ (.wav)
        db = musdb.DB(root=musdb_root, subsets=subset, is_wav=True)
    except Exception as e:
        print(f"Lỗi đọc dataset: {e}. Hãy kiểm tra lại đường dẫn musdb_root.")
        return

    tracks = db.tracks
    print(f"Tìm thấy {len(tracks)} bài hát. Bắt đầu xử lý...")

    # 3. Vòng lặp bóc tách và lưu file
    # Dùng tqdm để hiển thị thanh tiến trình cho ngầu và dễ theo dõi
    for track in tqdm(tracks, desc=f"Processing {subset}"):
        # Tên file an toàn (bỏ khoảng trắng và ký tự đặc biệt nếu cần, ở đây giữ nguyên tên track)
        safe_name = f"{track.name.replace('/', '_')}.wav"

        mix_path = os.path.join(mix_dir, safe_name)
        inst_path = os.path.join(inst_dir, safe_name)

        # Nếu file đã tồn tại thì bỏ qua (tiện lợi khi chạy lại script bị gián đoạn)
        if os.path.exists(mix_path) and os.path.exists(inst_path):
            continue

        # track.audio là bản mix tổng (giọng hát + nhạc cụ)
        mix_audio = track.audio
        # track.targets['accompaniment'].audio là bản instrumental (không có giọng hát)
        inst_audio = track.targets['accompaniment'].audio

        # Lưu ra file .wav (MUSDB18 mặc định sample rate là 44100Hz)
        sf.write(mix_path, mix_audio, track.rate)
        sf.write(inst_path, inst_audio, track.rate)

    print(f"\nHoàn tất! Dữ liệu đã được lưu tại: {output_dir}")


if __name__ == "__main__":
    # ==========================================
    # CẤU HÌNH ĐƯỜNG DẪN Ở ĐÂY
    # ==========================================
    # 1. Thay đường dẫn này tới thư mục MUSDB18 trên ổ cứng của bạn
    MUSDB_ROOT_DIR = "D:/musdb"

    # 2. Chạy cho tập Train (my_dataset)
    print("--- CHUẨN BỊ TẬP TRAIN ---")
    prepare_vocal_remover_dataset(
        musdb_root=MUSDB_ROOT_DIR,
        output_dir="my_dataset",
        subset="train"
    )

    # 3. Chạy cho tập Validation/Test (my_val_dataset)
    print("\n--- CHUẨN BỊ TẬP VALIDATION ---")
    prepare_vocal_remover_dataset(
        musdb_root=MUSDB_ROOT_DIR,
        output_dir="my_val_dataset",
        subset="test"
    )