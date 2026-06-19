import cv2

# 画像を読み込む
img = cv2.imread('red_ball.png')
# 画像を表示する
cv2.imshow('Red Ball', img)
# キー入力されるまで待機する（これがないとすぐにウィンドウが閉じてしまう）
cv2.waitKey(0)