class Question:
    def __init__(self, text, correct):
        self.text = text
        self.correct = correct


class Exam:
    def __init__(self):
        self.questions = []

    def add_question(self, q):
        self.questions.append(q)


class ExamSession:
    def __init__(self, student):
        self.student = student
        self.answers = {}
        self.score = 0

    def answer(self, index, ans):
        self.answers[index] = ans

    def submit(self, exam):
        score = 0
        for i, q in enumerate(exam.questions):
            if self.answers.get(i) == q.correct:
                score += 1
        self.score = score
        return score
