import cv2

# 画像を読み込む
img = cv2.imread('red_ball.png') # red_ball.pngは、赤いボールの画像ファイル、サイズは640x349ピクセル

# 画像の内容を表示する
print("===============imgの内容===============")
print(img)

# imgの配列長を表示する
print("===============imgの次元===============")
print(len(img)) # 349（画像の高さ）
print(len(img[0])) # 640（画像の幅）
print(len(img[0][0])) # 3（画像の色チャンネル数、BGRの順番で格納されている）