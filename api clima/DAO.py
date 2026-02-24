from agenda import ConnectionFactory
class UsuarioDao:
    def cadastrar(self,nome,email,senha):
        sql="""
            INSERT INTO usuarios (nome,email,senha)
            VALUES(?,?,?)
            """
        try:
            conn = ConnectionFactory.get_connection()
            cursor=conn.cursor() 
            cursor.execute(sql,(nome,email,senha))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Erro ao cadastrar usuario:{e}")
            return False
    def autenticar(self,email,senha):
        sql="""
            SELECT*FROM usuarios
            WHERE email = ? AND senha = ?
        """
        try:
            conn = ConnectionFactory.get_connection()
            cursor = conn.cursor()
            cursor.execute(sql,(email,senha))
            resultado = cursor.fetchone()
            cursor.close()
            conn.close()
            return resultado is not None
        except Exception as e:
            print(f"Erro ao autenticar: {e}")
            return False
        
    def consultar_todos(self):
        sql="SELECT id,nome,email FROM usuarios"
        try:
            conn = ConnectionFactory.get_connection()
            cursor = conn.cursor()
            cursor.execute(sql)
            usuarios = cursor.fetchall()
            cursor.close()
            conn.close()
            return usuarios
        except Exception as e:
            print(f"Erro ao consultar usuarios: {e}")
            return []
    def remover(self,email):
        sql_vertical="SELECT id FROM usuarios WHERE email = ?"
        sql_delete= "DELETE FROM usuarios WHERE email = ?"
        try:
            conn = ConnectionFactory.get_connection()
            cursor= conn.cursor()
            cursor.execute(sql_vertical,(email))    
            usuario = cursor.fetchone()
            if usuario is None:
                cursor.close()
                conn.close()
                return False
            cursor.execute(sql_delete,(email))
            conn.commit()
            cursor.close()
            conn.close()
            return True 
        except Exception as e:
            print(f"Erro ao remover usuario:{e}")
            return False