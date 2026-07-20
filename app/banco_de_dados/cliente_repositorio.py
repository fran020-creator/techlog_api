from app.banco_de_dados.local import BancoDeDadosLocal
from app.modelos.cliente import Cliente


class ClienteRepositorio:
    def __init__(self,banco_de_dados: BancoDeDadosLocal):
        self.db=banco_de_dados


    async def listar_clientes(self)->list[Cliente]:
        with self.bd.conectar() as conexao:
            cursor = conexao.cursor()
            cursor.execute("select id, nome, email, telefone from clientes")
            linhas = cursor.fetchall()
            clientes= [
                Cliente (id_ =linha[0],nome=linha[1],email=linha[2],telefone=linha[3])
                for linha in linhas
            ]
            return clientes