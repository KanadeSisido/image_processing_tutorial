# 赤い部分だけを白、そうでない部分を黒にする（マスク画像を作る）
import cv2

# 画像を読み込む
img = cv2.imread('red_ball.png') # red_ball.pngは、赤いボールの画像ファイル、サイズは640x349ピクセル

bgr_based_mask_img = cv2.inRange(img, (0, 0, 100), (100, 100, 255)) # cv2.inRangeは、指定した範囲内の色を白、それ以外を黒にするための関数、(0, 0, 100)はBGRの順番で指定された下限の色、(100, 100, 255)はBGRの順番で指定された上限の色

hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV) # cv2.COLOR_BGR2HSVは、BGRの順番で格納されている画像をHSVに変換するためのフラグ
hsv_based_mask_img = cv2.inRange(hsv_img, (0, 100, 100), (10, 255, 255)) # cv2.inRangeは、指定した範囲内の色を白、それ以外を黒にするための関数、(0, 100, 100)はHSVの順番で指定された下限の色、(10, 255, 255)はHSVの順番で指定された上限の色

# マスク画像を表示する
cv2.imshow('BGR Mask Ball', bgr_based_mask_img)
cv2.imshow('HSV Mask Ball', hsv_based_mask_img)
cv2.imshow('Original Ball', img)
cv2.waitKey(0)