# ぼかす
import cv2
import numpy as np

# 画像を読み込む
img = cv2.imread('red_ball.png') # red_ball.pngは、赤いボールの画像ファイル、サイズは640x349ピクセル

kernel_3 = np.ones((3, 3), np.float32) / 9 # カーネルを作成する、(9, 9)はカーネルのサイズ、np.float32はカーネルのデータ型、/ 81はカーネルの値を正規化するための操作
# カーネルの例
# [[1/9, 1/9, 1/9],
#  [1/9, 1/9, 1/9],
#  [1/9, 1/9, 1/9]]

blurred_img = cv2.filter2D(img, ddepth=-1, kernel=kernel_3) # cv2.filter2Dは、画像にカーネルを適用するための関数、-1は出力画像のデータ型を入力画像と同じにするためのフラグ、kernel_3は適用するカーネル

# ぼかした画像を表示する
cv2.imshow('Blurred Ball', blurred_img)
cv2.imshow('Original Ball', img)
cv2.waitKey(0)

# 簡単にやる方法

blurred_img_easy = cv2.blur(img, (5, 5)) # cv2.blurは、画像をぼかすための関数、(5, 5)はカーネルのサイズ
cv2.imshow('Blurred Ball (easy)', blurred_img_easy)
cv2.imshow('Original Ball', img)
cv2.waitKey(0)

# ぼかす方法の違いを比較する
gaussian_blurred_img = cv2.GaussianBlur(img, (5, 5), 0) # cv2.GaussianBlurは、画像をガウシアンフィルタでぼかすための関数、(5, 5)はカーネルのサイズ、0は標準偏差
cv2.imshow('Gaussian Blurred Ball', gaussian_blurred_img)
cv2.imshow('Blurred Ball (easy)', blurred_img_easy)
cv2.imshow('Original Ball', img)
cv2.waitKey(0)