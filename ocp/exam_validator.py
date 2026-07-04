from abc import ABC, abstractmethod

from .exam import Exam

class ExamValidator(ABC):
    '''Interface para validação de exames.'''
    
    @abstractmethod
    def validate(self, exam: Exam) -> bool:
        '''Valida um exame.'''
        pass