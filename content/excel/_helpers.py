"""Utilidades para declarar el contenido del curso de forma compacta."""
import json

COURSE_ID = "excel_001"


def lesson(mod, n, title, ctype, content):
    return {
        "id": f"{COURSE_ID}_m{mod:02d}_l{n:02d}",
        "title": title,
        "type": ctype,
        "content": content.strip(),
    }


def Q(question, options, answer, explanation=""):
    """answer = índice (0-based) de la opción correcta."""
    return {"q": question, "options": options, "answer": answer, "explanation": explanation}


def quiz(mod, n, title, questions):
    return {
        "id": f"{COURSE_ID}_m{mod:02d}_l{n:02d}",
        "title": title,
        "type": "quiz",
        "content": json.dumps(questions, ensure_ascii=False),
    }


def module(mod, title, lessons):
    return {"id": f"{COURSE_ID}_m{mod:02d}", "title": title, "lessons": lessons}
