# ハフ変換で赤いボールを認識する
import cv2
import numpy as np

# 画像を読み込む
img = cv2.imread('red_ball.png') # red_ball.pngは、赤いボールの画像ファイル、サイズは640x349ピクセル

# 画像をHSVに変換する
hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV) # cv2.COLOR_BGR2HSVは、BGRの順番で格納されている画像をHSVに変換するためのフラグ

# 赤い部分だけを白、そうでない部分を黒にする（マスク画像を作る）
bin_img_1 = cv2.inRange(hsv_img, (170, 50, 50), (179, 255, 255))
bin_img_2 = cv2.inRange(hsv_img, (0, 50, 50), (10, 255, 255))

bin_img = cv2.bitwise_or(bin_img_1, bin_img_2) # cv2.bitwise_orは、2つの画像を論理和で合成するための関数、bin_img_1とbin_img_2は、赤い部分だけを白、そうでない部分を黒にするマスク画像

cv2.imshow('Binary Shapes', bin_img)

# ハフ変換を使って円を検出する
circles = cv2.HoughCircles(bin_img, cv2.HOUGH_GRADIENT, 1, 20, param1=20, param2=17, minRadius=0, maxRadius=1000) # cv2.HoughCirclesは、ハフ変換を使って円を検出するための関数、cv2.HOUGH_GRADIENTは、ハフ変換のアルゴリズム、1は解像度の縮小率、20は円の中心間の最小距離、param1はCannyエッジ検出器の上限閾値、param2は円検出器の閾値、minRadiusは検出する円の最小半径、maxRadiusは検出する円の最大半径

print(circles) # 検出された円の座標と半径を表示する

# 検出された円を描画する
if circles is not None:
    circles = np.uint16(np.around(circles)) # 検出された円の座標と半径を整数に変換する
    for i in circles[0, :]:
        cv2.circle(img, (i[0], i[1]), i[2], (0, 255, 0), 2) # 検出された円を描画する、(i[0], i[1])は円の中心座標、i[2]は円の半径、(0, 255, 0)は円の色（緑）、2は円の線の太さ

# 検出された円を表示する
cv2.imshow('Detected Circles', img)
cv2.waitKey(0)