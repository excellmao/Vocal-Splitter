# Vocal Splitter

Ứng dụng đơn giản sử dụng deep-learning để tách lời và nhạc cụ từ bài hát.

## Cài đặt
Tải về qua .zip hay lệnh `git clone`

### Cài đặt packages cần thiết
```
pip install -r requirements.txt
```

## Cách sử dụng
Đoạn code sau tách file vào thành 2 file nhạc cụ và lời.
Chúng được lưu thành `tenfile_Instruments.wav` và `tenfile_Vocals.wav`

### Chạy trên CPU
```
python inference.py --input path/to/an/audio/file
```

### Chạy trên GPU (khuyên dùng)
```
python inference.py --input path/to/an/audio/file --gpu 0
```

### Các lựa chọn tùy chỉnh
`--tta` sử dụng Test-Time-Augmentation để cải thiện chất lượng đầu ra.
```
python inference.py --input path/to/an/audio/file --tta --gpu 0
```

`--postprocess` dựa vào âm lượng của giọng để tách nhạc cụ khỏi bản nhạc.
```
python inference.py --input path/to/an/audio/file --postprocess --gpu 0
```

## Tự train model

### Đặt dataset vào folder
Tách thành 2 folder: instruments (chứa các file chỉ nhạc cụ) và mixtures (chứa các file bản nhạc đầy đủ)
```
path/to/dataset/
  +- instruments/
  |    +- 01_foo_inst.wav
  |    +- 02_bar_inst.mp3
  |    +- ...
  +- mixtures/
       +- 01_foo_mix.wav
       +- 02_bar_mix.mp3
       +- ...
```

### Training
```
python train.py --dataset path/to/dataset --mixup_rate 0.5 --reduction_rate 0.5 --gpu 0
```

### Một số lưu ý
- Khi train có 2 biến số cần chú ý: traning loss và validation loss
- Khi validation loss dần cân bằng, có xu hướng tăng thì dừng train, tránh để AI học vẹt

## Nguồn
- Dataset sử dụng: https://zenodo.org/records/3338373
- Hoạt động dựa trên STFT và Spectrogram (xem cách hoạt động trong file .docx đi kèm)

## Google Colab
Chạy thử và xem biểu đồ Spectrogram tại [đây](https://colab.research.google.com/drive/1zJZDRm-E1Xdymzx4xfNZALt4P93B5sID?usp=sharing).