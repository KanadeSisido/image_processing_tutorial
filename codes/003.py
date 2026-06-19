# グレースケール画像を自力で作る

import cv2
import numpy as np

# 画像を読み込む
img = cv2.imread('red_ball.png') # red_ball.pngは、赤いボールの画像ファイル、サイズは640x349ピクセル

# グレースケールを自力で作る
# グレースケールの式： Y = 0.299 * R + 0.587 * G + 0.114 * B

# 画像のサイズを取得する
height = len(img) # 画像の高さ
width = len(img[0]) # 画像の幅

# グレースケール画像を作成するための空の配列を用意する
gray_img = np.zeros((height, width), dtype=np.uint8) # グレースケール画像は1チャンネルなので、2次元の配列を用意する

for i in range(height):
    for j in range(width):
        # BGRの順番で格納されているので、B, G, Rの値を取得する
        B = img[i][j][0]
        G = img[i][j][1]
        R = img[i][j][2]
        
        # グレースケールの値を計算する
        Y = 0.299 * R + 0.587 * G + 0.114 * B
        
        # グレースケール画像に値を代入する
        gray_img[i][j] = int(Y)

# グレースケール画像を表示する # グレースケール画像をNumPy配列に変換する
cv2.imshow('Gray Ball', gray_img)
cv2.waitKey(0)