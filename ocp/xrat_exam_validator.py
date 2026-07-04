from .exam_validator import ExamValidator
from .exam import Exam

class XRayExamValidator(ExamValidator):
    
    def validate(self, exam: Exam) -> bool:
        print("Validanfo exame de raio-x...")
        return True