from ultralytics import YOLO

def main():
    # 使用 Pose 預訓練模型
    model = YOLO('yolov8n-pose.pt') 

    model.train(
        data='custom_tag.yaml',
        epochs=50,               # 訓練輪數
        imgsz=640,
        batch=4,
        project='runs/train',    # 輸出位置
        name='tag_pose_exp',     # 實驗名稱
        device='cpu',            # 有顯卡改 0
        patience=10,
    )
    print("🚀 訓練完成！模型位於 runs/train/tag_pose_exp/weights/best.pt")

if __name__ == '__main__':
    main()