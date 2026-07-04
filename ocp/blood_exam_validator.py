from .exam_validator import ExamValidator
from .exam import Exam

class BloodExamValidator(ExamValidator):
    
    def validate(self, exam: Exam) -> bool:
        print("Validando exame de sangue...")
        return True