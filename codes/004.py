# グレースケール画像を楽に作る
import cv2

# 画像を読み込む
img = cv2.imread('red_ball.png') # red_ball.pngは、赤いボールの画像ファイル、サイズは640x349ピクセル
# グレースケール画像を作成する
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) # cv2.COLOR_BGR2GRAYは、BGRの順番で格納されている画像をグレースケールに変換するためのフラグ
# グレースケール画像を表示する
cv2.imshow('Gray Ball', gray_img)
cv2.waitKey(0)
