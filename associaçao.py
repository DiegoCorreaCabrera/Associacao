def cadastro_console():
    print("--- Formulário de Cadastro ---")
    nome = input("Digite seu nome: ")
    email = input("Digite seu e-mail: ")
    print("\nDados cadastrados:")
    print(f"Nome: {nome}")
    print(f"E-mail: {email}")

if __name__ == "__main__":
    cadastro_console()

import tkinter as tk
from tkinter import messagebox

def cadastrar_usuario():
       nome = entry_nome.get()
       email = entry_email.get()
       idade = entry_idade.get() 
       endereco = entry_endereco.get() 

print(f"Dados a serem salvos: Nome={nome}, Email={email}, Idade={idade}, Endereco={endereco}")

        messagebox.showinfo("Sucesso", "Cadastro efetuado com sucesso!")

        entry_nome.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        entry_idade.delete(0, tk.END)
        entry_endereco.delete(0, tk.END)
    else:
        messagebox.showwarning("Aviso", "Por favor, preencha todos os campos.")
        root = tk.Tk()
          root.title("Formulário de Cadastro Completo")
            root.geometry("350x300")
              tk.Label(root, text="Nome:").pack(pady=2)
          entry_nome = tk.Entry(root, width=30)
            entry_nome.pack(pady=2)
          tk.Label(root, text="E-mail:").pack(pady=2)
            entry_email = tk.Entry(root, width=30)
            entry_email.pack(pady=2)
          tk.Label(root, text="Idade:").pack(pady=2)
            entry_idade = tk.Entry(root, width=30)
            entry_idade.pack(pady=2)
          tk.Label(root, text="Endereço:").pack(pady=2)
            entry_endereco = tk.Entry(root, width=30)
            entry_endereco.pack(pady=2)
         button_cadastrar = tk.Button(root, text="Cadastrar", command=cadastrar_usuario)
         button_cadastrar.pack(pady=15) 
         root.mainloop()


