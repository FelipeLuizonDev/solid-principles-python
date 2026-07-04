'''
Exemplo original que viola o Open Closed Principle (OCP).

A validação dos exames era feita através de vários
if/elif, exigindo alterações na classe sempre que um
novo tipo de exame fosse adicionado.

A solução refatorada utiliza:

- Exam
- ExamValidator
- Validadores específicos para cada exame

class AprovaExame:

    def aprovar_solicitacao_exame(self, exame):

        if exame.tipo == "sangue":

            if self.verifica_condicoes_exame_sangue(exame):
                print("Exame sanguíneo aprovado!")

        elif exame.tipo == "raio-x":

            if self.verifica_condicoes_raio_x(exame):
                print("Raio-X aprovado!")

    def verifica_condicoes_exame_sangue(self, exame):
        pass

    def verifica_condicoes_raio_x(self, exame):
        pass


class Exame:

    def __init__(self, tipo):
        self.tipo = tipo


exame_sangue = Exame("sangue")
exame_raio_x = Exame("raio-x")

aprovador = AprovaExame()
'''