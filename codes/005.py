# 一定以上明るい部分を白、そうでない部分を黒にする（マスク画像を作る）
import cv2

# 画像を読み込む
img = cv2.imread('red_ball.png') # red_ball.pngは、赤いボールの画像ファイル、サイズは640x349ピクセル
# グレースケール画像を作成する
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) # cv2.COLOR_BGR2GRAYは、BGRの順番で格納されている画像をグレースケールに変換するためのフラグ
# グレースケール画像を表示する
cv2.imshow('Gray Ball', gray_img)

# 一定以上明るい部分を白、そうでない部分を黒にする（マスク画像を作る）
_, mask_img = cv2.threshold(gray_img, 100, 255, cv2.THRESH_BINARY) # cv2.thresholdは、グレースケール画像を二値化するための関数、200は閾値、255は最大値、cv2.THRESH_BINARYは、閾値以上の部分を最大値にするフラグ
# マスク画像を表示する
cv2.imshow('Mask Ball', mask_img)
cv2.waitKey(0)