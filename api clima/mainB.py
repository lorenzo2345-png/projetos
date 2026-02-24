from DAO import UsuarioDao

class Main:
  
    @staticmethod
    def main():
        dao =UsuarioDao()
        usuario = input("Informe usuário (email): ")
        senha = input("Informe a senha: ")

        if dao.autenticar(usuario, senha):
          print("Login realizado")
        else:
          print("Usuário ou senha incorretos")

if __name__ == "__main__":
    Main.main()
