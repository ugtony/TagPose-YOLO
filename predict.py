from ultralytics import YOLO
import cv2
import glob
import os
import random

def predict_and_show():
    # 這裡路徑對應 train.py 的設定
    model_path = 'runs/train/tag_pose_exp/weights/best.pt'
    if not os.path.exists(model_path):
        print(f"❌ 找不到模型: {model_path}，請先執行 uv run train.py")
        return

    model = YOLO(model_path)

    # 隨機找一張圖測試
    test_images = glob.glob('datasets/raw_images/*.jpg')
    if not test_images:
        print("沒有圖片可以測試，請先生成並標註資料")
        return
        
    target_img = random.choice(test_images)
    print(f"預測圖片: {target_img}")

    results = model(target_img)
    img = cv2.imread(target_img)
    
    for r in results:
        if r.keypoints is not None and r.keypoints.xy is not None:
            kpts = r.keypoints.xy.cpu().numpy()
            for pts in kpts:
                # 畫連線
                pts_int = pts.astype(int)
                for i in range(4):
                    cv2.line(img, tuple(pts_int[i]), tuple(pts_int[(i+1)%4]), (0, 255, 0), 2)
                # 畫點 (紅綠青橘)
                colors = [(0, 0, 255), (0, 255, 0), (255, 255, 0), (0, 165, 255)]
                for i, (x, y) in enumerate(pts):
                    if x==0 and y==0: continue
                    cv2.circle(img, (int(x), int(y)), 6, colors[i], -1)

    cv2.imshow("Result", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == '__main__':
    predict_and_show()