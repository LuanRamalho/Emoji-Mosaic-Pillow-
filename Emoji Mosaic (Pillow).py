from PIL import Image, ImageDraw, ImageFont

# Cria uma nova imagem RGB com fundo preto
img = Image.new("RGB", (300, 300), "black")
d = ImageDraw.Draw(img)

# Carrega a fonte padrão
font = ImageFont.load_default()

# Desenha emojis em uma grade de 20x20 pixels
for y in range(0, 300, 20):
    for x in range(0, 300, 20):
        d.text((x, y), "😀", fill=(255, 255, 0), font=font)

# Exibe a imagem
img.show()
