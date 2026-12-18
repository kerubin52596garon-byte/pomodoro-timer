from PIL import Image

# 元のアイコン画像を開く
img = Image.open("icon.png")

# PNG形式にして180×180ピクセルに変更
img = img.convert("RGBA")
img = img.resize((180, 180), Image.Resampling.LANCZOS)

# 新しい名前で保存
img.save("apple-touch-icon.png")

print("アイコン画像を作成しました！")