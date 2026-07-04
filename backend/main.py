from fastapi import FastAPI
import pymupdf

app = FastAPI()

question_doc = pymupdf.open("./past_exams/r7/am1/question.pdf")
answer_doc = pymupdf.open("./past_exams/r7/am1/answear.pdf")

page = question_doc[0]

rect = pymupdf.Rect(50, 100, 400, 300)

text = page.get_text("text", clip=rect)

@app.get("/")
def read_root():
    return {"test": text }