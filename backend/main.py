
import fitz

doc = fitz.open("./past_exams/test.pdf")
page = doc[0]

blocks = page.get_text("blocks", sort=True)

for block in blocks:
    print(f"block_no: {block[5]}")
    print(f"text: {block[4]}")
    print(f"Bbox: {block[0:4]}")