from .exam import Exam
from .exam_validator import ExamValidator

class ExamApprover:
    '''Responsável por aprovar exames utilizando um validador.'''
    
    def approve(self, validator: ExamValidator, exam: Exam) -> None:
        if validator.validate(exam):
            print("Exame aprovado!")
        else:
            print("Exame reprovado!")